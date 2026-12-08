# D2-C2 (D_2(C_2)): data/json/D2-C2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B" ],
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
            ("pointer") := "rotation/C2#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "rotation/C2#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "rotation/C2#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 1, 1 ], [ 1, -1 ] ],
    ("classes") := [ [ "E" ], [ "C2" ] ],
    ("rows") := [ [ "A" ], [ "B" ] ]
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
      ("irrep") := "B"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n01" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B" ],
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
        ("a") := "B",
        ("b") := "B",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D2#",
    ("H") := "rotation/C2#",
    ("abstract_type") := "rotation/D2#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV",
        ("properties") := [ "the toroidal moment" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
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
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "D_2h1'" ),
    ("gap_smallgroup_id") := "rotation/D2#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "2'2'2",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D2#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C2v#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D2#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C2v#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n01",
    ("normalizer") := rec( ("index") := 8, ("symbol") := "D_4h1'" ),
    ("preimage") := "magnetic-double/2D2-C2#",
    ("symbol") := "D_2(C_2)",
    ("symmetry_number") := "rotation/D2#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D2#/subduction_basis",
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
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/0/A"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/1/A"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/2/A"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/3/A"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/4/A"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/0/A"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/1/A"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/2/A"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/3/A"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/4/A"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/0/B1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/1/B1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/2/B1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/3/B1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/4/B1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/0/B1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/1/B1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/2/B1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/g/table/3/B1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D2#/subduction_o3/parities/u/table/4/B1"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D2#/invariants",
      ("axial_odd") := "rotation/C2v#/invariants",
      ("polar_even") := "rotation/D2#/invariants",
      ("polar_odd") := "rotation/C2v#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 7 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 9 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 15 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 5 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 16 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 7 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 12 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 24 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 12 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 15 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec(
          ("a") := 1,
          ("b") := 1,
          ("basis") := [ rec( ("1,0,0;0,1,0") := 1 ), rec( ("0,1,0;1,0,0") := 1 ) ]
        ),
        rec(
          ("a") := 1,
          ("b") := 2,
          ("basis") := [
            rec( ("1,0,0;0,1,1") := 1 ),
            rec( ("0,1,0;1,0,1") := 1 ),
            rec( ("0,0,1;1,1,0") := 1 )
          ]
        ),
        rec(
          ("a") := 1,
          ("b") := 3,
          ("basis") := [
            rec( ("1,0,0;2,1,0") := 1 ),
            rec( ("1,0,0;0,3,0") := 1 ),
            rec( ("1,0,0;0,1,2") := 1 ),
            rec( ("0,1,0;3,0,0") := 1 ),
            rec( ("0,1,0;1,2,0") := 1 ),
            rec( ("0,1,0;1,0,2") := 1 ),
            rec( ("0,0,1;1,1,1") := 1 )
          ]
        ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [
            rec( ("2,0,0;0,0,1") := 1 ),
            rec( ("1,0,1;1,0,0") := 1 ),
            rec( ("0,2,0;0,0,1") := 1 ),
            rec( ("0,1,1;0,1,0") := 1 ),
            rec( ("0,0,2;0,0,1") := 1 )
          ]
        ),
        "rotation/D2#/invariants/vector_pairs/1/polynomials/4",
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec( ("3,0,0;0,1,0") := 1 ),
            rec( ("2,1,0;1,0,0") := 1 ),
            rec( ("1,2,0;0,1,0") := 1 ),
            rec( ("1,1,1;0,0,1") := 1 ),
            rec( ("1,0,2;0,1,0") := 1 ),
            rec( ("0,3,0;1,0,0") := 1 ),
            rec( ("0,1,2;1,0,0") := 1 )
          ]
        )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D2#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D2#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 9 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 15 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 16 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 24 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 12 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 15 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("1,0,0;0,1,0") := 1 ), rec( ("0,1,0;1,0,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;0,1,1") := 1 ),
              rec( ("0,1,0;1,0,1") := 1 ),
              rec( ("0,0,1;1,1,0") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;2,1,0") := 1 ),
              rec( ("1,0,0;0,3,0") := 1 ),
              rec( ("1,0,0;0,1,2") := 1 ),
              rec( ("0,1,0;3,0,0") := 1 ),
              rec( ("0,1,0;1,2,0") := 1 ),
              rec( ("0,1,0;1,0,2") := 1 ),
              rec( ("0,0,1;1,1,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;0,0,1") := 1 ),
              rec( ("1,0,1;1,0,0") := 1 ),
              rec( ("0,2,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/D2#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;0,1,0") := 1 ),
              rec( ("2,1,0;1,0,0") := 1 ),
              rec( ("1,2,0;0,1,0") := 1 ),
              rec( ("1,1,1;0,0,1") := 1 ),
              rec( ("1,0,2;0,1,0") := 1 ),
              rec( ("0,3,0;1,0,0") := 1 ),
              rec( ("0,1,2;1,0,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D2#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D2#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C2v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C2v#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C2v#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C2v#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C2v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := "rotation/C2v#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D2#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D2#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 9 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 15 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 16 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 24 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 12 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 15 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("1,0,0;0,1,0") := 1 ), rec( ("0,1,0;1,0,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;0,1,1") := 1 ),
              rec( ("0,1,0;1,0,1") := 1 ),
              rec( ("0,0,1;1,1,0") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;2,1,0") := 1 ),
              rec( ("1,0,0;0,3,0") := 1 ),
              rec( ("1,0,0;0,1,2") := 1 ),
              rec( ("0,1,0;3,0,0") := 1 ),
              rec( ("0,1,0;1,2,0") := 1 ),
              rec( ("0,1,0;1,0,2") := 1 ),
              rec( ("0,0,1;1,1,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;0,0,1") := 1 ),
              rec( ("1,0,1;1,0,0") := 1 ),
              rec( ("0,2,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/D2#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;0,1,0") := 1 ),
              rec( ("2,1,0;1,0,0") := 1 ),
              rec( ("1,2,0;0,1,0") := 1 ),
              rec( ("1,1,1;0,0,1") := 1 ),
              rec( ("1,0,2;0,1,0") := 1 ),
              rec( ("0,3,0;1,0,0") := 1 ),
              rec( ("0,1,2;1,0,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/C2v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C2v#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D2-C2.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 4 ),
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 2 ),
            rec( ("irrep") := "B3", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 8,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 4, 5, 13, 14, 22 ] ),
          ("electric-toroidal") := rec( ("count") := [ 4, 5, 13, 14, 22 ] ),
          ("magnetic") := rec( ("count") := [ 1, 8, 10, 17, 19 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 8, 10, 17, 19 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 1, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 1, 4 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 7, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 7, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 9 ),
            rec( ("irrep") := "B1", ("multiplicity") := 4 ),
            rec( ("irrep") := "B2", ("multiplicity") := 6 ),
            rec( ("irrep") := "B3", ("multiplicity") := 6 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 21,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 9, 16, 34, 41, 59 ] ),
          ("electric-toroidal") := rec( ("count") := [ 9, 16, 34, 41, 59 ] ),
          ("magnetic") := rec( ("count") := [ 4, 21, 29, 46, 54 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 4, 21, 29, 46, 54 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 9, 7, 9 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 9, 7, 9 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 17, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 17, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("orbifold") := rec(
    ("G") := "rotation/D2#/orbifold",
    ("H") := "rotation/C2#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/D2#/orbifold",
      ("axial_odd") := "rotation/C2v#/orbifold",
      ("polar_even") := "rotation/D2#/orbifold",
      ("polar_odd") := "rotation/C2v#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/D2#/permutation_representations",
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 2 ], ("sign") := -1 ),
    rec( ("class") := "C2pp", ("elements") := [ 3 ], ("sign") := -1 )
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
      ("irrep") := "A",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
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
          ("corepresentation") := "B",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "B2",
      ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "B",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "B3",
      ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 121,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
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
          ("J") := 2,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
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
          ("J") := 3,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := -1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 4,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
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
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 4 ),
          ("kappa") := 4,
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
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := -1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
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
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 5,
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
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 4 ),
          ("kappa") := 7,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 4 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 4 ),
          ("kappa") := 4,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := -1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 4 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := -1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 4 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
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
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 4 ),
          ("kappa") := 4,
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
          ("kappa") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 6,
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
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 4 ),
          ("kappa") := 8,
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
          ("from") := rec( ("irrep") := "B1", ("kappa") := 5 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 8, ("q") := [ 1, 1 ] ), rec( ("m") := -8, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 5 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 4 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 5 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 4 ),
          ("kappa") := 4,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("from") := rec( ("irrep") := "A", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := 1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := -1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 4 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := -1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 5 ),
          ("kappa") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := -1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 1 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 2 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 3 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 4 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B3", ("kappa") := 5 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/D2#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("A") := 1, ("B") := 0 ),
      rec( ("A") := 1, ("B") := 2 ),
      rec( ("A") := 3, ("B") := 2 ),
      rec( ("A") := 3, ("B") := 4 ),
      rec( ("A") := 5, ("B") := 4 ),
      rec( ("A") := 5, ("B") := 6 ),
      rec( ("A") := 7, ("B") := 6 )
    ],
    ("u") := [
      rec( ("A") := 1, ("B") := 0 ),
      rec( ("A") := 1, ("B") := 2 ),
      rec( ("A") := 3, ("B") := 2 ),
      rec( ("A") := 3, ("B") := 4 ),
      rec( ("A") := 5, ("B") := 4 ),
      rec( ("A") := 5, ("B") := 6 ),
      rec( ("A") := 7, ("B") := 6 )
    ]
  ),
  ("subduction_o3") := "rotation/C2#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/D2#/subgroup_lattice",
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
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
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
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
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
    )
  ],
  ("unitary_irreps") := "rotation/C2#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 19,
            ("1,2") := 43,
            ("1,3") := 65,
            ("2,1") := 37,
            ("2,2") := 88,
            ("3,1") := 65
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 22,
            ("1,2") := 43,
            ("1,3") := 71,
            ("2,1") := 43,
            ("2,2") := 88,
            ("3,1") := 71
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 22,
            ("1,2") := 43,
            ("1,3") := 71,
            ("2,1") := 43,
            ("2,2") := 88,
            ("3,1") := 71
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 19,
            ("1,2") := 37,
            ("1,3") := 65,
            ("2,1") := 43,
            ("2,2") := 88,
            ("3,1") := 65
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 1, 4 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 4, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 1, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 4, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 54,
            ("1,2") := 117,
            ("1,3") := 183,
            ("2,1") := 107,
            ("2,2") := 236,
            ("3,1") := 183
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 59,
            ("1,2") := 117,
            ("1,3") := 193,
            ("2,1") := 117,
            ("2,2") := 236,
            ("3,1") := 193
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 59,
            ("1,2") := 117,
            ("1,3") := 193,
            ("2,1") := 117,
            ("2,2") := 236,
            ("3,1") := 193
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 54,
            ("1,2") := 107,
            ("1,3") := 183,
            ("2,1") := 117,
            ("2,2") := 236,
            ("3,1") := 183
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 9, 7, 9 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 9, 12, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 9, 7, 9 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 9, 12, 4 ] )
      )
    )
  ]
);
