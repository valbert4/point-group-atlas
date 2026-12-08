# C2h-S2 (C_2h(S_2)): data/json/C2h-S2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "Au" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "Ag",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S2#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S2#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 1, 1 ], [ 1, -1 ] ],
    ("classes") := [ [ "E" ], [ "i" ] ],
    ("rows") := [ [ "Ag" ], [ "Au" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Ag"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Au"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n02" ),
  ("fusion") := rec(
    ("corepresentations") := [ "Ag", "Au" ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "Ag",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/C2h#",
    ("H") := "rotation/S2#",
    ("abstract_type") := "rotation/C2h#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "Bg",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
      rec(
        ("irrep") := "Bu",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "Bu",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "Bg",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "Bg",
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "D_infh1'" ),
    ("gap_smallgroup_id") := "rotation/C2h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "2'/m'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C2#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 0, 1 ], [ 0, -1, 0 ] ],
        ("record") := "rotation/C1v#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C2h#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C2h#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n02",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "D_infh1'"
    ),
    ("preimage") := "magnetic-double/2C2h-S2#",
    ("symbol") := "C_2h(S_2)",
    ("symmetry_number") := "rotation/C2h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/C2h#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "Ag",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "Au",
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
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/0/Bg"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/1/Bg"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/2/Bg"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/3/Bg"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/4/Bg"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/0/Bg"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/1/Bg"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/2/Bg"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/g/table/3/Bg"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C2h#/subduction_o3/parities/u/table/4/Bg"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/C2#/invariants",
      ("axial_odd") := "rotation/C1v#/invariants",
      ("polar_even") := "rotation/C2h#/invariants",
      ("polar_odd") := "rotation/C2h#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 10 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 20 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 32 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 48 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 24 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 48 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [
            rec( ("2,0,0;1,0,0") := 1 ),
            rec( ("2,0,0;0,1,0") := 1 ),
            rec( ("1,1,0;1,0,0") := 1 ),
            rec( ("1,1,0;0,1,0") := 1 ),
            rec( ("1,0,1;0,0,1") := 1 ),
            rec( ("0,2,0;1,0,0") := 1 ),
            rec( ("0,2,0;0,1,0") := 1 ),
            rec( ("0,1,1;0,0,1") := 1 ),
            rec( ("0,0,2;1,0,0") := 1 ),
            rec( ("0,0,2;0,1,0") := 1 )
          ]
        ),
        "rotation/C2h#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/C2h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/C2h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 14 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 30 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 20 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 48 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 48 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 48 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 30 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("1,0,0;0,0,1") := 1 ),
              rec( ("0,1,0;0,0,1") := 1 ),
              rec( ("0,0,1;1,0,0") := 1 ),
              rec( ("0,0,1;0,1,0") := 1 )
            ]
          ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;2,0,1") := 1 ),
              rec( ("1,0,0;1,1,1") := 1 ),
              rec( ("1,0,0;0,2,1") := 1 ),
              rec( ("1,0,0;0,0,3") := 1 ),
              rec( ("0,1,0;2,0,1") := 1 ),
              rec( ("0,1,0;1,1,1") := 1 ),
              rec( ("0,1,0;0,2,1") := 1 ),
              rec( ("0,1,0;0,0,3") := 1 ),
              rec( ("0,0,1;3,0,0") := 1 ),
              rec( ("0,0,1;2,1,0") := 1 ),
              rec( ("0,0,1;1,2,0") := 1 ),
              rec( ("0,0,1;1,0,2") := 1 ),
              rec( ("0,0,1;0,3,0") := 1 ),
              rec( ("0,0,1;0,1,2") := 1 )
            ]
          ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/C2h#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;0,0,1") := 1 ),
              rec( ("2,1,0;0,0,1") := 1 ),
              rec( ("2,0,1;1,0,0") := 1 ),
              rec( ("2,0,1;0,1,0") := 1 ),
              rec( ("1,2,0;0,0,1") := 1 ),
              rec( ("1,1,1;1,0,0") := 1 ),
              rec( ("1,1,1;0,1,0") := 1 ),
              rec( ("1,0,2;0,0,1") := 1 ),
              rec( ("0,3,0;0,0,1") := 1 ),
              rec( ("0,2,1;1,0,0") := 1 ),
              rec( ("0,2,1;0,1,0") := 1 ),
              rec( ("0,1,2;0,0,1") := 1 ),
              rec( ("0,0,3;1,0,0") := 1 ),
              rec( ("0,0,3;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/C2h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/C2h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C2h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C2h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C2h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C2h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 20 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 32 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 48 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 24 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 48 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;1,0,0") := 1 ),
              rec( ("2,0,0;0,1,0") := 1 ),
              rec( ("1,1,0;1,0,0") := 1 ),
              rec( ("1,1,0;0,1,0") := 1 ),
              rec( ("1,0,1;0,0,1") := 1 ),
              rec( ("0,2,0;1,0,0") := 1 ),
              rec( ("0,2,0;0,1,0") := 1 ),
              rec( ("0,1,1;0,0,1") := 1 ),
              rec( ("0,0,2;1,0,0") := 1 ),
              rec( ("0,0,2;0,1,0") := 1 )
            ]
          ),
          "rotation/C2h#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/C2h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/C2h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 14 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 21 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 30 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 20 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 32 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 48 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 28 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 48 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 24 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 48 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 30 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("1,0,0;0,0,1") := 1 ),
              rec( ("0,1,0;0,0,1") := 1 ),
              rec( ("0,0,1;1,0,0") := 1 ),
              rec( ("0,0,1;0,1,0") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;1,0,1") := 1 ),
              rec( ("1,0,0;0,1,1") := 1 ),
              rec( ("0,1,0;1,0,1") := 1 ),
              rec( ("0,1,0;0,1,1") := 1 ),
              rec( ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;1,1,0") := 1 ),
              rec( ("0,0,1;0,2,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;2,0,1") := 1 ),
              rec( ("1,0,0;1,1,1") := 1 ),
              rec( ("1,0,0;0,2,1") := 1 ),
              rec( ("1,0,0;0,0,3") := 1 ),
              rec( ("0,1,0;2,0,1") := 1 ),
              rec( ("0,1,0;1,1,1") := 1 ),
              rec( ("0,1,0;0,2,1") := 1 ),
              rec( ("0,1,0;0,0,3") := 1 ),
              rec( ("0,0,1;3,0,0") := 1 ),
              rec( ("0,0,1;2,1,0") := 1 ),
              rec( ("0,0,1;1,2,0") := 1 ),
              rec( ("0,0,1;1,0,2") := 1 ),
              rec( ("0,0,1;0,3,0") := 1 ),
              rec( ("0,0,1;0,1,2") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;1,0,0") := 1 ),
              rec( ("2,0,0;0,1,0") := 1 ),
              rec( ("1,1,0;1,0,0") := 1 ),
              rec( ("1,1,0;0,1,0") := 1 ),
              rec( ("1,0,1;0,0,1") := 1 ),
              rec( ("0,2,0;1,0,0") := 1 ),
              rec( ("0,2,0;0,1,0") := 1 ),
              rec( ("0,1,1;0,0,1") := 1 ),
              rec( ("0,0,2;1,0,0") := 1 ),
              rec( ("0,0,2;0,1,0") := 1 )
            ]
          ),
          "rotation/C2h#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;0,0,1") := 1 ),
              rec( ("2,1,0;0,0,1") := 1 ),
              rec( ("2,0,1;1,0,0") := 1 ),
              rec( ("2,0,1;0,1,0") := 1 ),
              rec( ("1,2,0;0,0,1") := 1 ),
              rec( ("1,1,1;1,0,0") := 1 ),
              rec( ("1,1,1;0,1,0") := 1 ),
              rec( ("1,0,2;0,0,1") := 1 ),
              rec( ("0,3,0;0,0,1") := 1 ),
              rec( ("0,2,1;1,0,0") := 1 ),
              rec( ("0,2,1;0,1,0") := 1 ),
              rec( ("0,1,2;0,0,1") := 1 ),
              rec( ("0,0,3;1,0,0") := 1 ),
              rec( ("0,0,3;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/C1v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("1,0,0;1,0,0") := 1 ),
              rec( ("1,0,0;0,1,0") := 1 ),
              rec( ("0,1,0;1,0,0") := 1 ),
              rec( ("0,1,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;2,0,0") := 1 ),
              rec( ("1,0,0;1,1,0") := 1 ),
              rec( ("1,0,0;0,2,0") := 1 ),
              rec( ("1,0,0;0,0,2") := 1 ),
              rec( ("0,1,0;2,0,0") := 1 ),
              rec( ("0,1,0;1,1,0") := 1 ),
              rec( ("0,1,0;0,2,0") := 1 ),
              rec( ("0,1,0;0,0,2") := 1 ),
              rec( ("0,0,1;1,0,1") := 1 ),
              rec( ("0,0,1;0,1,1") := 1 )
            ]
          ),
          "rotation/C2h#/invariants/vector_pairs/2/polynomials/2",
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;1,0,0") := 1 ),
              rec( ("2,0,0;0,1,0") := 1 ),
              rec( ("1,1,0;1,0,0") := 1 ),
              rec( ("1,1,0;0,1,0") := 1 ),
              rec( ("1,0,1;0,0,1") := 1 ),
              rec( ("0,2,0;1,0,0") := 1 ),
              rec( ("0,2,0;0,1,0") := 1 ),
              rec( ("0,1,1;0,0,1") := 1 ),
              rec( ("0,0,2;1,0,0") := 1 ),
              rec( ("0,0,2;0,1,0") := 1 )
            ]
          ),
          "rotation/C2h#/invariants/vector_pairs/2/polynomials/4",
          "rotation/C2h#/invariants/vector_pairs/2/polynomials/5"
        ]
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/C2h-S2.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Ag",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ag", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 4, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 2, 0, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Au",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ag", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 4, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 2, 0, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 6 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 6, 0, 24, 0, 42 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 12, 0, 30, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 15, 0, 33, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 21, 0, 39 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 6, 0, 12 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 12, 0, 6 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 15, 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 15 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 15 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 10 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 25,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 15, 0, 65, 0, 115 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 35, 0, 85, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 40, 0, 90, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 10, 0, 60, 0, 110 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 15, 0, 35 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 35, 0, 15 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 40, 0, 10 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 10, 0, 40 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("orbifold") := rec(
    ("G") := "rotation/C2h#/orbifold",
    ("H") := "rotation/S2#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/C2#/orbifold",
      ("axial_odd") := "rotation/C1v#/orbifold",
      ("polar_even") := "rotation/C2h#/orbifold",
      ("polar_odd") := "rotation/C2h#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/C2h#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 1 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 3 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ag",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Ag",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ag",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Bg",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Au",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Au",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Au",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Bu",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 3,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 4 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 3 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 4 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 3 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 4 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 5 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 6 ),
          ("kappa") := 11,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 7 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 9,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 3 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 4 ),
          ("kappa") := 11,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 5 ),
          ("kappa") := 12,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 6 ),
          ("kappa") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 7 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 3 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 4 ),
          ("kappa") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 5 ),
          ("kappa") := 12,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 6 ),
          ("kappa") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 7 ),
          ("kappa") := 14,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 8 ),
          ("kappa") := 15,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 7 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 8 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 9 ),
          ("kappa") := 9,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 11,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 3 ),
          ("kappa") := 12,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 4 ),
          ("kappa") := 13,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 5 ),
          ("kappa") := 14,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 6 ),
          ("kappa") := 15,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 7 ),
          ("kappa") := 16,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 8 ),
          ("kappa") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 3 ),
          ("kappa") := 3,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 7 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 8 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 9 ),
          ("kappa") := 9,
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
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 3 ),
          ("kappa") := 12,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 4 ),
          ("kappa") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 5 ),
          ("kappa") := 14,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 6 ),
          ("kappa") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 7 ),
          ("kappa") := 16,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 8 ),
          ("kappa") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 9 ),
          ("kappa") := 18,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 10 ),
          ("kappa") := 19,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 5 ),
          ("kappa") := 5,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 6 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 7 ),
          ("kappa") := 7,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 8 ),
          ("kappa") := 8,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 9 ),
          ("kappa") := 9,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 10 ),
          ("kappa") := 10,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := 1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 11 ),
          ("kappa") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 10, ("q") := [ 1, 1 ] ), rec( ("m") := -10, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 12,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 13,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 3 ),
          ("kappa") := 14,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 4 ),
          ("kappa") := 15,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 5 ),
          ("kappa") := 16,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 6 ),
          ("kappa") := 17,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 7 ),
          ("kappa") := 18,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 8 ),
          ("kappa") := 19,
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 9 ),
          ("kappa") := 20,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 10 ),
          ("kappa") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/C2h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("Ag") := 1, ("Au") := 0 ),
      rec( ("Ag") := 3, ("Au") := 0 ),
      rec( ("Ag") := 5, ("Au") := 0 ),
      rec( ("Ag") := 7, ("Au") := 0 ),
      rec( ("Ag") := 9, ("Au") := 0 ),
      rec( ("Ag") := 11, ("Au") := 0 ),
      rec( ("Ag") := 13, ("Au") := 0 )
    ],
    ("u") := [
      rec( ("Ag") := 0, ("Au") := 1 ),
      rec( ("Ag") := 0, ("Au") := 3 ),
      rec( ("Ag") := 0, ("Au") := 5 ),
      rec( ("Ag") := 0, ("Au") := 7 ),
      rec( ("Ag") := 0, ("Au") := 9 ),
      rec( ("Ag") := 0, ("Au") := 11 ),
      rec( ("Ag") := 0, ("Au") := 13 )
    ]
  ),
  ("subduction_o3") := "rotation/S2#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/C2h#/subgroup_lattice",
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
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("record") := "magnetic/C2h-S2#",
        ("symbol") := "C_2h(S_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Ag",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Au",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "rotation/S2#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 10, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 10, ("1,3") := 16, ("2,1") := 10, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 10, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 0, ("1,3") := 14, ("2,1") := 0, ("2,2") := 20, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Ag",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 10, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 10, ("1,3") := 16, ("2,1") := 10, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 10, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 0, ("1,3") := 14, ("2,1") := 0, ("2,2") := 20, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Au",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 84, ("1,3") := 0, ("2,1") := 0, ("2,2") := 168, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 42,
            ("1,2") := 84,
            ("1,3") := 138,
            ("2,1") := 84,
            ("2,2") := 168,
            ("3,1") := 138
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 84, ("2,2") := 168, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 39,
            ("1,2") := 0,
            ("1,3") := 132,
            ("2,1") := 0,
            ("2,2") := 168,
            ("3,1") := 132
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 6, 6, 6 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 6, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 0, 12 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 0, 12 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 230, ("1,3") := 0, ("2,1") := 0, ("2,2") := 460, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 115,
            ("1,2") := 230,
            ("1,3") := 380,
            ("2,1") := 230,
            ("2,2") := 460,
            ("3,1") := 380
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 230, ("2,2") := 460, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 110,
            ("1,2") := 0,
            ("1,3") := 370,
            ("2,1") := 0,
            ("2,2") := 460,
            ("3,1") := 370
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 15, 20, 15 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 15, 10 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 15, 0, 35 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 15, 0, 35 ] )
      )
    )
  ]
);
