# O-T (O(T)): data/json/O-T.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "2E", "T" ],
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
        ("b") := "2E",
        ("couplings") := [
          rec(
            ("c") := "2E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/2/couplings/0",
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
            ("c") := "2E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "2E",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "T",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "2E",
        ("couplings") := [
          rec(
            ("c") := "1E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "T",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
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
            ("N") := 3,
            ("c") := "1E",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "2E",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T",
            ("kappa") := 1,
            ("phase") := "i",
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
    ("characters") := [
      [ 1, 1, 1, 1 ],
      [ 1, E(3), -1+-1*E(3), 1 ],
      [ 1, -1+-1*E(3), E(3), 1 ],
      [ 3, 0, 0, -1 ]
    ],
    ("classes") := [ [ "E" ], [ "C3" ], [ "C32" ], [ "C2" ] ],
    ("rows") := [ [ "A" ], [ "1E" ], [ "2E" ], [ "T" ] ]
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
      ("irrep") := "1E"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1, 0 ], [ 1, 0, 0 ], [ 0, 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "T"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n09" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E", "2E", "T" ],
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
        ("b") := "2E",
        ("terms") := [ rec( ("corepresentation") := "2E", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "T",
        ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1E",
        ("terms") := [ rec( ("corepresentation") := "2E", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "2E",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "T",
        ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "2E",
        ("terms") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "T",
        ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "T",
        ("b") := "T",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/O#",
    ("H") := "rotation/T#",
    ("abstract_type") := "rotation/O#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "A2",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "C_i1'" ),
    ("gap_smallgroup_id") := "rotation/O#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "4'32'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/O#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Td#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/O#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Td#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n09",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "O_h1'" ),
    ("preimage") := "magnetic-double/2O-T#",
    ("symbol") := "O(T)",
    ("symmetry_number") := "rotation/O#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/O#/subduction_basis",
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
        ("corepresentation") := "1E",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2E",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("conjugator") := "rotation/T#/subduction_unitary/levels/0/chain/image/conjugator",
        ("corepresentation") := "T",
        ("dim") := 3,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 3 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := E(4), ("generator") := 4 ) ], ("degree") := 6 )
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
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/0/A2"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/1/A2"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/2/A2"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/3/A2"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/4/A2"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/0/A2"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/1/A2"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/2/A2"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/g/table/3/A2"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/O#/subduction_o3/parities/u/table/4/A2"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/O#/invariants",
      ("axial_odd") := "rotation/Td#/invariants",
      ("polar_even") := "rotation/O#/invariants",
      ("polar_odd") := "rotation/Td#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 1 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 4 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 2 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec(
          ("a") := 1,
          ("b") := 3,
          ("basis") := [
            rec(
              ("0,0,1;0,2,1") := -1,
              ("0,0,1;2,0,1") := 1,
              ("0,1,0;0,1,2") := 1,
              ("0,1,0;2,1,0") := -1,
              ("1,0,0;1,0,2") := -1,
              ("1,0,0;1,2,0") := 1
            )
          ]
        ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
        ),
        "rotation/O#/invariants/vector_pairs/1/polynomials/4",
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec(
              ("0,1,2;0,1,0") := -1,
              ("0,2,1;0,0,1") := 1,
              ("1,0,2;1,0,0") := 1,
              ("1,2,0;1,0,0") := -1,
              ("2,0,1;0,0,1") := -1,
              ("2,1,0;0,1,0") := 1
            )
          ]
        )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/O#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/O#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,0,1;0,2,1") := -1,
                ("0,0,1;2,0,1") := 1,
                ("0,1,0;0,1,2") := 1,
                ("0,1,0;2,1,0") := -1,
                ("1,0,0;1,0,2") := -1,
                ("1,0,0;1,2,0") := 1
              )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
          ),
          "rotation/O#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,1,2;0,1,0") := -1,
                ("0,2,1;0,0,1") := 1,
                ("1,0,2;1,0,0") := 1,
                ("1,2,0;1,0,0") := -1,
                ("2,0,1;0,0,1") := -1,
                ("2,1,0;0,1,0") := 1
              )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/O#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/O#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Td#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/Td#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/Td#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/Td#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Td#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := "rotation/Td#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/O#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/O#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,0,1;0,2,1") := -1,
                ("0,0,1;2,0,1") := 1,
                ("0,1,0;0,1,2") := 1,
                ("0,1,0;2,1,0") := -1,
                ("1,0,0;1,0,2") := -1,
                ("1,0,0;1,2,0") := 1
              )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
          ),
          "rotation/O#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,1,2;0,1,0") := -1,
                ("0,2,1;0,0,1") := 1,
                ("1,0,2;1,0,0") := 1,
                ("1,2,0;1,0,0") := -1,
                ("2,0,1;0,0,1") := -1,
                ("2,1,0;0,1,0") := 1
              )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/Td#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/Td#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/O-T.json.gz",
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
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "T",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 2, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 3, 2, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 1, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 1, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 1, 1, 2 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 2, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 3, 2, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 1, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 1, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 1, 1, 2 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 3 ),
            rec( ("irrep") := "E", ("multiplicity") := 2 ),
            rec( ("irrep") := "T1", ("multiplicity") := 2 ),
            rec( ("irrep") := "T2", ("multiplicity") := 4 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 12,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 2, 6, 6, 11 ] ),
          ("electric-toroidal") := rec( ("count") := [ 3, 2, 6, 6, 11 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 4, 9, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 4, 4, 9, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 3, 2, 6, 3, 6, 2, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 3, 2, 6, 3, 6, 2, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 4, 4, 9, 4, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 3, 4 ], ("numerator") := [ 0, 4, 4, 9, 4, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "T",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "E", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2", ("multiplicity") := 2 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/O#/orbifold",
    ("H") := "rotation/T#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/O#/orbifold",
      ("axial_odd") := "rotation/Td#/orbifold",
      ("polar_even") := "rotation/O#/orbifold",
      ("polar_odd") := "rotation/Td#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/O#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 1, 2, 3, 4, 5, 6 ], ("sign") := -1 ),
    rec( ("class") := "C3", ("elements") := [ 7, 8, 9, 10, 11, 12, 13, 14 ], ("sign") := 1 ),
    rec( ("class") := "C23", ("elements") := [ 15, 16, 17 ], ("sign") := 1 ),
    rec( ("class") := "C26", ("elements") := [ 18, 19, 20, 21, 22, 23 ], ("sign") := -1 )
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
          ("corepresentation") := "A",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E",
      ("terms") := [
        rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("multiplicity") := 1 )
      ]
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
      ("irrep") := "T1",
      ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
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
      ("irrep") := "T2",
      ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 61,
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
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -1 ), rec( ("e") := -1, ("m") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 3 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 0 ),
                rec( ("e") := E(4), ("m") := 2 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 0 ),
                rec( ("e") := E(4), ("m") := 2 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -1 ), rec( ("e") := 1, ("m") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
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
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -3, ("m") := -1 ),
                rec( ("e") := 3, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 3, 1 ] ),
                rec( ("m") := 1, ("q") := [ 3, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 3 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 5, 1 ] ),
                rec( ("m") := 1, ("q") := [ -5, 1 ] ),
                rec( ("m") := 3, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -3 ),
                rec( ("e") := 5, ("m") := -1 ),
                rec( ("e") := 5, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -2, ("q") := [ 1, 1 ] ), rec( ("m") := 2, ("q") := [ 1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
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
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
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
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -4+-8*E(3), ("m") := -2 ),
                rec( ("e") := -10, ("m") := 0 ),
                rec( ("e") := -4+-8*E(3), ("m") := 2 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 7, 1 ] ),
                rec( ("m") := 1, ("q") := [ 7, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -7, ("m") := -1 ),
                rec( ("e") := 7, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -4, ("q") := [ 1, 1 ] ), rec( ("m") := 4, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -1, ("m") := -1 ),
                rec( ("e") := -1, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 1, 1 ] ),
                rec( ("m") := 1, ("q") := [ -1, 1 ] ),
                rec( ("m") := 3, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -4 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 2 ),
                rec( ("e") := -1*E(4), ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -4 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 2 ),
                rec( ("e") := -1*E(4), ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := 15, ("m") := -1 ),
                rec( ("e") := -15, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -4 ),
                rec( ("e") := 54, ("m") := 0 ),
                rec( ("e") := 5, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := -29, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := 14, ("m") := 1 ),
                rec( ("e") := 29, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 29, 1 ] ),
                rec( ("m") := -1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 3, ("q") := [ 29, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -4 ),
                rec( ("e") := 14, ("m") := 0 ),
                rec( ("e") := -3, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 3, 1 ] ),
                rec( ("m") := -1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 1, ("q") := [ 14, 1 ] ),
                rec( ("m") := 3, ("q") := [ -3, 1 ] ),
                rec( ("m") := 5, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := -3, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := -14, ("m") := 1 ),
                rec( ("e") := -3, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -2, ("q") := [ 1, 1 ] ), rec( ("m") := 2, ("q") := [ 1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ -33, 1 ] ),
                rec( ("m") := 2, ("q") := [ -33, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -6 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -4 ),
                rec( ("e") := 15*E(4), ("m") := -2 ),
                rec( ("e") := 56*E(12)+-28*E(12)^3, ("m") := 0 ),
                rec( ("e") := 15*E(4), ("m") := 2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 4 ),
                rec( ("e") := E(4), ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -6 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -4 ),
                rec( ("e") := 15*E(4), ("m") := -2 ),
                rec( ("e") := -56*E(12)+28*E(12)^3, ("m") := 0 ),
                rec( ("e") := 15*E(4), ("m") := 2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 4 ),
                rec( ("e") := E(4), ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 5, 1 ] ),
                rec( ("m") := -1, ("q") := [ -6, 1 ] ),
                rec( ("m") := 1, ("q") := [ -6, 1 ] ),
                rec( ("m") := 3, ("q") := [ 5, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -5 ),
                rec( ("e") := 5, ("m") := -3 ),
                rec( ("e") := 6, ("m") := -1 ),
                rec( ("e") := -6, ("m") := 1 ),
                rec( ("e") := -5, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -4, ("q") := [ 1, 1 ] ), rec( ("m") := 4, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := 11, ("m") := -1 ),
                rec( ("e") := 11, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 11, 1 ] ),
                rec( ("m") := 1, ("q") := [ -11, 1 ] ),
                rec( ("m") := 5, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 3, ("m") := -6 ),
                rec( ("e") := 55, ("m") := -2 ),
                rec( ("e") := -55, ("m") := 2 ),
                rec( ("e") := -3, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 3, ("m") := -5 ),
                rec( ("e") := -17, ("m") := -3 ),
                rec( ("e") := -18, ("m") := -1 ),
                rec( ("e") := -18, ("m") := 1 ),
                rec( ("e") := -17, ("m") := 3 ),
                rec( ("e") := 3, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 3, 1 ] ),
                rec( ("m") := -3, ("q") := [ 17, 1 ] ),
                rec( ("m") := -1, ("q") := [ -18, 1 ] ),
                rec( ("m") := 1, ("q") := [ 18, 1 ] ),
                rec( ("m") := 3, ("q") := [ -17, 1 ] ),
                rec( ("m") := 5, ("q") := [ -3, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -6 ),
                rec( ("e") := 27, ("m") := -2 ),
                rec( ("e") := -27, ("m") := 2 ),
                rec( ("e") := 1, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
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
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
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
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -4+-8*E(3), ("m") := -4 ),
                rec( ("e") := -11, ("m") := -2 ),
                rec( ("e") := 11, ("m") := 2 ),
                rec( ("e") := 4+8*E(3), ("m") := 4 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 14, ("m") := -3 ),
                rec( ("e") := -49, ("m") := -1 ),
                rec( ("e") := 49, ("m") := 1 ),
                rec( ("e") := -14, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 14, 1 ] ),
                rec( ("m") := -1, ("q") := [ 49, 1 ] ),
                rec( ("m") := 1, ("q") := [ 49, 1 ] ),
                rec( ("m") := 3, ("q") := [ 14, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 7, ("m") := -4 ),
                rec( ("e") := 50, ("m") := 0 ),
                rec( ("e") := 7, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := -107, ("m") := -5 ),
                rec( ("e") := 121, ("m") := -3 ),
                rec( ("e") := 165, ("m") := -1 ),
                rec( ("e") := -165, ("m") := 1 ),
                rec( ("e") := -121, ("m") := 3 ),
                rec( ("e") := 107, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ 107, 1 ] ),
                rec( ("m") := -3, ("q") := [ 121, 1 ] ),
                rec( ("m") := -1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 3, ("q") := [ 121, 1 ] ),
                rec( ("m") := 5, ("q") := [ 107, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -25, ("m") := -4 ),
                rec( ("e") := 66, ("m") := 0 ),
                rec( ("e") := -25, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ -26, 1 ] ),
                rec( ("m") := -1, ("q") := [ 39, 1 ] ),
                rec( ("m") := 1, ("q") := [ -39, 1 ] ),
                rec( ("m") := 3, ("q") := [ 26, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := 26, ("m") := -3 ),
                rec( ("e") := 39, ("m") := -1 ),
                rec( ("e") := 39, ("m") := 1 ),
                rec( ("e") := 26, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ -65, 1 ] ),
                rec( ("m") := 2, ("q") := [ -65, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ 21, 1 ] ),
                rec( ("m") := -3, ("q") := [ 121, 1 ] ),
                rec( ("m") := -1, ("q") := [ 165, 1 ] ),
                rec( ("m") := 1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 3, ("q") := [ -121, 1 ] ),
                rec( ("m") := 5, ("q") := [ -21, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := 21, ("m") := -5 ),
                rec( ("e") := -121, ("m") := -3 ),
                rec( ("e") := 165, ("m") := -1 ),
                rec( ("e") := 165, ("m") := 1 ),
                rec( ("e") := -121, ("m") := 3 ),
                rec( ("e") := 21, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 5, 1 ] ),
                rec( ("m") := -2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 6, ("q") := [ 5, 1 ] )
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
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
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
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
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
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 64+128*E(3), ("m") := -6 ),
                rec( ("e") := 364, ("m") := -4 ),
                rec( ("e") := -858, ("m") := 0 ),
                rec( ("e") := 364, ("m") := 4 ),
                rec( ("e") := 64+128*E(3), ("m") := 6 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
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
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -64+-128*E(3), ("m") := -6 ),
                rec( ("e") := 364, ("m") := -4 ),
                rec( ("e") := -858, ("m") := 0 ),
                rec( ("e") := 364, ("m") := 4 ),
                rec( ("e") := -64+-128*E(3), ("m") := 6 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ -42, 1 ] ),
                rec( ("m") := -1, ("q") := [ -55, 1 ] ),
                rec( ("m") := 1, ("q") := [ -55, 1 ] ),
                rec( ("m") := 3, ("q") := [ -42, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := -42, ("m") := -3 ),
                rec( ("e") := 55, ("m") := -1 ),
                rec( ("e") := -55, ("m") := 1 ),
                rec( ("e") := 42, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 3, 1 ] ),
                rec( ("m") := -4, ("q") := [ -70, 1 ] ),
                rec( ("m") := 4, ("q") := [ 70, 1 ] ),
                rec( ("m") := 8, ("q") := [ -3, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 5, 1 ] ),
                rec( ("m") := -5, ("q") := [ 19, 1 ] ),
                rec( ("m") := -3, ("q") := [ -39, 1 ] ),
                rec( ("m") := -1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 3, ("q") := [ -39, 1 ] ),
                rec( ("m") := 5, ("q") := [ 19, 1 ] ),
                rec( ("m") := 7, ("q") := [ 5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -7 ),
                rec( ("e") := -19, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := -143, ("m") := -1 ),
                rec( ("e") := 143, ("m") := 1 ),
                rec( ("e") := 39, ("m") := 3 ),
                rec( ("e") := 19, ("m") := 5 ),
                rec( ("e") := -5, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ 78, 1 ] ),
                rec( ("m") := 4, ("q") := [ -78, 1 ] ),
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
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 14, ("m") := -3 ),
                rec( ("e") := -15, ("m") := -1 ),
                rec( ("e") := -15, ("m") := 1 ),
                rec( ("e") := 14, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 14, 1 ] ),
                rec( ("m") := -1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 1, ("q") := [ -15, 1 ] ),
                rec( ("m") := 3, ("q") := [ -14, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -6 ),
                rec( ("e") := 49, ("m") := -2 ),
                rec( ("e") := -49, ("m") := 2 ),
                rec( ("e") := -5, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -7 ),
                rec( ("e") := -109, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := 143, ("m") := -1 ),
                rec( ("e") := 143, ("m") := 1 ),
                rec( ("e") := -39, ("m") := 3 ),
                rec( ("e") := -109, ("m") := 5 ),
                rec( ("e") := 5, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 5, 1 ] ),
                rec( ("m") := -5, ("q") := [ 109, 1 ] ),
                rec( ("m") := -3, ("q") := [ -39, 1 ] ),
                rec( ("m") := -1, ("q") := [ -143, 1 ] ),
                rec( ("m") := 1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 3, ("q") := [ 39, 1 ] ),
                rec( ("m") := 5, ("q") := [ -109, 1 ] ),
                rec( ("m") := 7, ("q") := [ -5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -21, ("m") := -6 ),
                rec( ("e") := 143, ("m") := -2 ),
                rec( ("e") := -143, ("m") := 2 ),
                rec( ("e") := 21, ("m") := 6 )
              ],
              ("mu") := 3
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
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -34, 1 ] ),
                rec( ("m") := 4, ("q") := [ 34, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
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
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -8 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -6 ),
                rec( ("e") := 14*E(4), ("m") := -4 ),
                rec( ("e") := 52*E(12)+-26*E(12)^3, ("m") := -2 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("m") := 2 ),
                rec( ("e") := -14*E(4), ("m") := 4 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 6 ),
                rec( ("e") := -1*E(4), ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -8 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -6 ),
                rec( ("e") := 14*E(4), ("m") := -4 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("m") := -2 ),
                rec( ("e") := 52*E(12)+-26*E(12)^3, ("m") := 2 ),
                rec( ("e") := -14*E(4), ("m") := 4 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 6 ),
                rec( ("e") := -1*E(4), ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -102, ("m") := -3 ),
                rec( ("e") := 153, ("m") := -1 ),
                rec( ("e") := -153, ("m") := 1 ),
                rec( ("e") := 102, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 102, 1 ] ),
                rec( ("m") := -1, ("q") := [ 153, 1 ] ),
                rec( ("m") := 1, ("q") := [ 153, 1 ] ),
                rec( ("m") := 3, ("q") := [ 102, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -9, ("m") := -8 ),
                rec( ("e") := 612, ("m") := -4 ),
                rec( ("e") := 2890, ("m") := 0 ),
                rec( ("e") := 612, ("m") := 4 ),
                rec( ("e") := -9, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 33, ("m") := -9 ),
                rec( ("e") := 4195, ("m") := -7 ),
                rec( ("e") := 38584, ("m") := -3 ),
                rec( ("e") := 51194, ("m") := -1 ),
                rec( ("e") := -51194, ("m") := 1 ),
                rec( ("e") := -38584, ("m") := 3 ),
                rec( ("e") := -4195, ("m") := 7 ),
                rec( ("e") := -33, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 33, 1 ] ),
                rec( ("m") := -7, ("q") := [ -4195, 1 ] ),
                rec( ("m") := -3, ("q") := [ -38584, 1 ] ),
                rec( ("m") := -1, ("q") := [ 51194, 1 ] ),
                rec( ("m") := 1, ("q") := [ 51194, 1 ] ),
                rec( ("m") := 3, ("q") := [ -38584, 1 ] ),
                rec( ("m") := 7, ("q") := [ -4195, 1 ] ),
                rec( ("m") := 9, ("q") := [ 33, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 48, ("m") := -8 ),
                rec( ("e") := 931, ("m") := -4 ),
                rec( ("e") := -1430, ("m") := 0 ),
                rec( ("e") := 931, ("m") := 4 ),
                rec( ("e") := 48, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -41, ("m") := -7 ),
                rec( ("e") := 292, ("m") := -5 ),
                rec( ("e") := 364, ("m") := -3 ),
                rec( ("e") := 286, ("m") := -1 ),
                rec( ("e") := -286, ("m") := 1 ),
                rec( ("e") := -364, ("m") := 3 ),
                rec( ("e") := -292, ("m") := 5 ),
                rec( ("e") := 41, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -7, ("q") := [ 41, 1 ] ),
                rec( ("m") := -5, ("q") := [ 292, 1 ] ),
                rec( ("m") := -3, ("q") := [ -364, 1 ] ),
                rec( ("m") := -1, ("q") := [ 286, 1 ] ),
                rec( ("m") := 1, ("q") := [ 286, 1 ] ),
                rec( ("m") := 3, ("q") := [ -364, 1 ] ),
                rec( ("m") := 5, ("q") := [ 292, 1 ] ),
                rec( ("m") := 7, ("q") := [ 41, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -8 ),
                rec( ("e") := -84, ("m") := -4 ),
                rec( ("e") := 286, ("m") := 0 ),
                rec( ("e") := -84, ("m") := 4 ),
                rec( ("e") := 5, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ -15, 1 ] ),
                rec( ("m") := -3, ("q") := [ 77, 1 ] ),
                rec( ("m") := -1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 1, ("q") := [ 165, 1 ] ),
                rec( ("m") := 3, ("q") := [ -77, 1 ] ),
                rec( ("m") := 5, ("q") := [ 15, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -15, ("m") := -5 ),
                rec( ("e") := -77, ("m") := -3 ),
                rec( ("e") := -165, ("m") := -1 ),
                rec( ("e") := -165, ("m") := 1 ),
                rec( ("e") := -77, ("m") := 3 ),
                rec( ("e") := -15, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ 63, 1 ] ),
                rec( ("m") := 2, ("q") := [ 63, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -7, ("q") := [ 167, 1 ] ),
                rec( ("m") := -5, ("q") := [ 820, 1 ] ),
                rec( ("m") := -3, ("q") := [ -1092, 1 ] ),
                rec( ("m") := -1, ("q") := [ -2002, 1 ] ),
                rec( ("m") := 1, ("q") := [ 2002, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1092, 1 ] ),
                rec( ("m") := 5, ("q") := [ -820, 1 ] ),
                rec( ("m") := 7, ("q") := [ -167, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -167, ("m") := -7 ),
                rec( ("e") := 820, ("m") := -5 ),
                rec( ("e") := 1092, ("m") := -3 ),
                rec( ("e") := -2002, ("m") := -1 ),
                rec( ("e") := -2002, ("m") := 1 ),
                rec( ("e") := 1092, ("m") := 3 ),
                rec( ("e") := 820, ("m") := 5 ),
                rec( ("e") := -167, ("m") := 7 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 21, 1 ] ),
                rec( ("m") := -2, ("q") := [ -13, 1 ] ),
                rec( ("m") := 2, ("q") := [ -13, 1 ] ),
                rec( ("m") := 6, ("q") := [ 21, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ -19, 1 ] ),
                rec( ("m") := -2, ("q") := [ -494, 1 ] ),
                rec( ("m") := 2, ("q") := [ -494, 1 ] ),
                rec( ("m") := 6, ("q") := [ -19, 1 ] ),
                rec( ("m") := 10, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -10 ),
                rec( ("e") := 5*E(4), ("m") := -6 ),
                rec( ("e") := 160*E(12)+-80*E(12)^3, ("m") := -4 ),
                rec( ("e") := 250*E(4), ("m") := -2 ),
                rec( ("e") := 704*E(12)+-352*E(12)^3, ("m") := 0 ),
                rec( ("e") := 250*E(4), ("m") := 2 ),
                rec( ("e") := 160*E(12)+-80*E(12)^3, ("m") := 4 ),
                rec( ("e") := 5*E(4), ("m") := 6 ),
                rec( ("e") := E(4), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 2 ),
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
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -10 ),
                rec( ("e") := 5*E(4), ("m") := -6 ),
                rec( ("e") := -160*E(12)+80*E(12)^3, ("m") := -4 ),
                rec( ("e") := 250*E(4), ("m") := -2 ),
                rec( ("e") := -704*E(12)+352*E(12)^3, ("m") := 0 ),
                rec( ("e") := 250*E(4), ("m") := 2 ),
                rec( ("e") := -160*E(12)+80*E(12)^3, ("m") := 4 ),
                rec( ("e") := 5*E(4), ("m") := 6 ),
                rec( ("e") := E(4), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("m") := -10 ),
                rec( ("e") := -394, ("m") := -8 ),
                rec( ("e") := 1581+3162*E(3), ("m") := -6 ),
                rec( ("e") := 4488, ("m") := -4 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := -2 ),
                rec( ("e") := -9724, ("m") := 0 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := 2 ),
                rec( ("e") := 4488, ("m") := 4 ),
                rec( ("e") := 1581+3162*E(3), ("m") := 6 ),
                rec( ("e") := -394, ("m") := 8 ),
                rec( ("e") := 1+2*E(3), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ -27, 1 ] ),
                rec( ("m") := -3, ("q") := [ 39, 1 ] ),
                rec( ("m") := -1, ("q") := [ -13, 1 ] ),
                rec( ("m") := 1, ("q") := [ -13, 1 ] ),
                rec( ("m") := 3, ("q") := [ 39, 1 ] ),
                rec( ("m") := 5, ("q") := [ -27, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -9 ),
                rec( ("e") := 27, ("m") := -5 ),
                rec( ("e") := 39, ("m") := -3 ),
                rec( ("e") := 13, ("m") := -1 ),
                rec( ("e") := -13, ("m") := 1 ),
                rec( ("e") := -39, ("m") := 3 ),
                rec( ("e") := -27, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -66, 1 ] ),
                rec( ("m") := 4, ("q") := [ 66, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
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
          ("from") := rec( ("irrep") := "T1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 7, 1 ] ),
                rec( ("m") := -7, ("q") := [ 95, 1 ] ),
                rec( ("m") := -5, ("q") := [ 476, 1 ] ),
                rec( ("m") := -3, ("q") := [ 748, 1 ] ),
                rec( ("m") := -1, ("q") := [ -1326, 1 ] ),
                rec( ("m") := 1, ("q") := [ -1326, 1 ] ),
                rec( ("m") := 3, ("q") := [ 748, 1 ] ),
                rec( ("m") := 5, ("q") := [ 476, 1 ] ),
                rec( ("m") := 7, ("q") := [ 95, 1 ] ),
                rec( ("m") := 9, ("q") := [ 7, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("m") := -9 ),
                rec( ("e") := 95, ("m") := -7 ),
                rec( ("e") := -476, ("m") := -5 ),
                rec( ("e") := 748, ("m") := -3 ),
                rec( ("e") := 1326, ("m") := -1 ),
                rec( ("e") := -1326, ("m") := 1 ),
                rec( ("e") := -748, ("m") := 3 ),
                rec( ("e") := 476, ("m") := 5 ),
                rec( ("e") := -95, ("m") := 7 ),
                rec( ("e") := 7, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 11, 1 ] ),
                rec( ("m") := -4, ("q") := [ 34, 1 ] ),
                rec( ("m") := 4, ("q") := [ -34, 1 ] ),
                rec( ("m") := 8, ("q") := [ -11, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -114, ("m") := -3 ),
                rec( ("e") := -95, ("m") := -1 ),
                rec( ("e") := -95, ("m") := 1 ),
                rec( ("e") := -114, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 114, 1 ] ),
                rec( ("m") := -1, ("q") := [ -95, 1 ] ),
                rec( ("m") := 1, ("q") := [ 95, 1 ] ),
                rec( ("m") := 3, ("q") := [ -114, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -13, ("m") := -10 ),
                rec( ("e") := 513, ("m") := -6 ),
                rec( ("e") := 2622, ("m") := -2 ),
                rec( ("e") := -2622, ("m") := 2 ),
                rec( ("e") := -513, ("m") := 6 ),
                rec( ("e") := 13, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 91, ("m") := -9 ),
                rec( ("e") := 2399, ("m") := -7 ),
                rec( ("e") := -5576, ("m") := -3 ),
                rec( ("e") := 22542, ("m") := -1 ),
                rec( ("e") := 22542, ("m") := 1 ),
                rec( ("e") := -5576, ("m") := 3 ),
                rec( ("e") := 2399, ("m") := 7 ),
                rec( ("e") := 91, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 91, 1 ] ),
                rec( ("m") := -7, ("q") := [ -2399, 1 ] ),
                rec( ("m") := -3, ("q") := [ 5576, 1 ] ),
                rec( ("m") := -1, ("q") := [ 22542, 1 ] ),
                rec( ("m") := 1, ("q") := [ -22542, 1 ] ),
                rec( ("m") := 3, ("q") := [ -5576, 1 ] ),
                rec( ("m") := 7, ("q") := [ 2399, 1 ] ),
                rec( ("m") := 9, ("q") := [ -91, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 19, ("m") := -10 ),
                rec( ("e") := 2941, ("m") := -6 ),
                rec( ("e") := -3094, ("m") := -2 ),
                rec( ("e") := 3094, ("m") := 2 ),
                rec( ("e") := -2941, ("m") := 6 ),
                rec( ("e") := -19, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2", ("kappa") := 3 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -9 ),
                rec( ("e") := -35, ("m") := -7 ),
                rec( ("e") := 132, ("m") := -5 ),
                rec( ("e") := 20, ("m") := -3 ),
                rec( ("e") := 390, ("m") := -1 ),
                rec( ("e") := 390, ("m") := 1 ),
                rec( ("e") := 20, ("m") := 3 ),
                rec( ("e") := 132, ("m") := 5 ),
                rec( ("e") := -35, ("m") := 7 ),
                rec( ("e") := 5, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 5, 1 ] ),
                rec( ("m") := -7, ("q") := [ 35, 1 ] ),
                rec( ("m") := -5, ("q") := [ 132, 1 ] ),
                rec( ("m") := -3, ("q") := [ -20, 1 ] ),
                rec( ("m") := -1, ("q") := [ 390, 1 ] ),
                rec( ("m") := 1, ("q") := [ -390, 1 ] ),
                rec( ("m") := 3, ("q") := [ 20, 1 ] ),
                rec( ("m") := 5, ("q") := [ -132, 1 ] ),
                rec( ("m") := 7, ("q") := [ -35, 1 ] ),
                rec( ("m") := 9, ("q") := [ -5, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -10 ),
                rec( ("e") := -5, ("m") := -6 ),
                rec( ("e") := 650, ("m") := -2 ),
                rec( ("e") := -650, ("m") := 2 ),
                rec( ("e") := 5, ("m") := 6 ),
                rec( ("e") := -1, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/O#/subduction_basis",
    ("full_set") := "rotation/O#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E") := 0, ("2E") := 0, ("A") := 1, ("T") := 0 ),
      rec( ("1E") := 0, ("2E") := 0, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 0, ("2E") := 0, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 0, ("T") := 3 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 2, ("T") := 3 )
    ],
    ("u") := [
      rec( ("1E") := 0, ("2E") := 0, ("A") := 1, ("T") := 0 ),
      rec( ("1E") := 0, ("2E") := 0, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 0, ("2E") := 0, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 0, ("T") := 3 ),
      rec( ("1E") := 1, ("2E") := 1, ("A") := 2, ("T") := 3 )
    ]
  ),
  ("subduction_o3") := "rotation/T#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/O#/subgroup_lattice",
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
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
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
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n03" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("record") := "magnetic/D4-D2#",
        ("symbol") := "D_4(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n05" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("record") := "rotation/T#",
        ("symbol") := "T"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("record") := "magnetic/O-T#",
        ("symbol") := "O(T)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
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
      ("corepresentation") := "1E",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ]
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
        rec( ("corepresentation") := "2E", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/T#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 1, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 1, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 1, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 10, ("2,1") := 5, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 10, ("2,1") := 8, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "T",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 10, ("2,1") := 5, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 10, ("2,1") := 8, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 21, ("1,3") := 29, ("2,1") := 16, ("2,2") := 43, ("3,1") := 29 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 21,
            ("1,3") := 34,
            ("2,1") := 21,
            ("2,2") := 43,
            ("3,1") := 34
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 21,
            ("1,3") := 34,
            ("2,1") := 21,
            ("2,2") := 43,
            ("3,1") := 34
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 16, ("1,3") := 29, ("2,1") := 21, ("2,2") := 43, ("3,1") := 29 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 3, 2, 6, 3, 6, 2, 3 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 3, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 3, 2, 6, 3, 6, 2, 3 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 3, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2 ]
        )
      )
    )
  ]
);
