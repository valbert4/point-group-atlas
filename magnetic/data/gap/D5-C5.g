# D5-C5 (D_5(C_5)): data/json/D5-C5.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E1", "2E1", "1E2", "2E2" ],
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
            ("pointer") := "rotation/C5#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "rotation/C5#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "rotation/C5#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C5#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1 ],
      [ 1, E(5), E(5)^2, E(5)^3, -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3 ],
      [ 1, -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, E(5)^3, E(5)^2, E(5) ],
      [ 1, E(5)^2, -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, E(5), E(5)^3 ],
      [ 1, E(5)^3, E(5), -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, E(5)^2 ]
    ],
    ("classes") := [ [ "E" ], [ "C5" ], [ "C52" ], [ "C53" ], [ "C54" ] ],
    ("rows") := [ [ "A" ], [ "1E1" ], [ "2E1" ], [ "1E2" ], [ "2E2" ] ]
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
      ("irrep") := "1E1"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E2"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E2"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n02" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E1", "2E1", "1E2", "2E2" ],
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
        ("a") := "A",
        ("b") := "2E1",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E2",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E2",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E2",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E2",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E2",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D5#",
    ("H") := "rotation/C5#",
    ("abstract_type") := "rotation/D5#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV",
        ("properties") := [ "the toroidal moment" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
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
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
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
    ("centralizer") := rec( ("normalizer_index") := 10, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := "rotation/D5#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "52'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D5#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [
          [ E(20)+-1/2*E(20)^3+1/2*E(20)^5+-1/2*E(20)^7, -1/2+-1/2*E(5)^2+-1/2*E(5)^3, 0 ],
          [ 1/2+1/2*E(5)^2+1/2*E(5)^3, E(20)+-1/2*E(20)^3+1/2*E(20)^5+-1/2*E(20)^7, 0 ],
          [ 0, 0, 1 ]
        ],
        ("record") := "rotation/C5v#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D5#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [
          [ E(20)+-1/2*E(20)^3+1/2*E(20)^5+-1/2*E(20)^7, -1/2+-1/2*E(5)^2+-1/2*E(5)^3, 0 ],
          [ 1/2+1/2*E(5)^2+1/2*E(5)^3, E(20)+-1/2*E(20)^3+1/2*E(20)^5+-1/2*E(20)^7, 0 ],
          [ 0, 0, 1 ]
        ],
        ("record") := "rotation/C5v#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n02",
    ("normalizer") := rec( ("index") := 8, ("symbol") := "D_10h1'" ),
    ("preimage") := "magnetic-double/2D5-C5#",
    ("symbol") := "D_5(C_5)",
    ("symmetry_number") := "rotation/D5#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D5#/subduction_basis",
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
        ("corepresentation") := "1E1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "5" ) ], ("degree") := 5 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 5 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2E1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "5" ) ], ("degree") := 5 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 5 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "1E2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "5" ) ], ("degree") := 5 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 5 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2E2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "5" ) ], ("degree") := 5 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 5 ], ("numerator") := [ 1 ] )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/0/A2"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/1/A2"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/2/A2"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/3/A2"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/4/A2"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/0/A2"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/1/A2"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/2/A2"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/g/table/3/A2"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D5#/subduction_o3/parities/u/table/4/A2"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D5#/invariants",
      ("axial_odd") := "rotation/C5v#/invariants",
      ("polar_even") := "rotation/D5#/invariants",
      ("polar_odd") := "rotation/C5v#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 3 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 5 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 8 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 12 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 8 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 6 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 12 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 5 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec(
          ("a") := 1,
          ("b") := 1,
          ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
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
            rec(
              ("0,1,0;1,2,0") := -1,
              ("0,1,0;3,0,0") := -1,
              ("1,0,0;0,3,0") := 1,
              ("1,0,0;2,1,0") := 1
            ),
            rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 )
          ]
        ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [
            rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
            rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
            rec( ("0,0,2;0,0,1") := 1 )
          ]
        ),
        "rotation/D5#/invariants/vector_pairs/1/polynomials/4",
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec(
              ("0,3,0;1,0,0") := -1,
              ("1,2,0;0,1,0") := 1,
              ("2,1,0;1,0,0") := -1,
              ("3,0,0;0,1,0") := 1
            ),
            rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 )
          ]
        )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D5#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D5#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 12 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 8 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 6 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 5 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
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
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/D5#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D5#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D5#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C5v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C5v#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C5v#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C5v#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C5v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := "rotation/C5v#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D5#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D5#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 12 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 8 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 6 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 5 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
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
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/D5#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/C5v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C5v#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D5-C5.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 3 ),
            rec( ("irrep") := "E1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 7,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 2, 6, 4, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 3, 2, 6, 4, 9 ] ),
          ("magnetic") := rec( ("count") := [ 0, 5, 3, 7, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 5, 3, 7, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 3, 2, 3, 2, 3, 2, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 3, 2, 3, 2, 3, 2, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 5, 3, 2, 3, 5 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 5, 3, 2, 3, 5 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 5 ),
            rec( ("irrep") := "E1", ("multiplicity") := 5 ),
            rec( ("irrep") := "E2", ("multiplicity") := 5 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 15,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 5, 15, 15, 25 ] ),
          ("electric-toroidal") := rec( ("count") := [ 5, 5, 15, 15, 25 ] ),
          ("magnetic") := rec( ("count") := [ 0, 10, 10, 20, 20 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 10, 10, 20, 20 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 5, 0, 5 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 5, 0, 5 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 10 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 10 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("orbifold") := rec(
    ("G") := "rotation/D5#/orbifold",
    ("H") := "rotation/C5#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/D5#/orbifold",
      ("axial_odd") := "rotation/C5v#/orbifold",
      ("polar_even") := "rotation/D5#/orbifold",
      ("polar_odd") := "rotation/C5v#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/D5#/permutation_representations",
  ("representative") := 5,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C5", ("elements") := [ 1, 2 ], ("sign") := 1 ),
    rec( ("class") := "C52", ("elements") := [ 3, 4 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 5, 6, 7, 8, 9 ], ("sign") := -1 )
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
          ("corepresentation") := "1E1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1",
      ("terms") := [
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E2",
      ("terms") := [
        rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E2", ("multiplicity") := 1 )
      ]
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
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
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
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ) ]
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
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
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
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 8 ) ], ("mu") := 1 ) ]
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
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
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
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := 1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 4,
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
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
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
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -6 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E2", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/D5#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 3 ),
      rec( ("1E1") := 3, ("1E2") := 2, ("2E1") := 3, ("2E2") := 2, ("A") := 3 )
    ],
    ("u") := [
      rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 3 ),
      rec( ("1E1") := 3, ("1E2") := 2, ("2E1") := 3, ("2E2") := 2, ("A") := 3 )
    ]
  ),
  ("subduction_o3") := "rotation/C5#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/D5#/subgroup_lattice",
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
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("record") := "magnetic/D5-C5#",
        ("symbol") := "D_5(C_5)",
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
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "rotation/C5#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 20, ("1,3") := 24, ("2,1") := 14, ("2,2") := 39, ("3,1") := 24 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 20,
            ("1,3") := 30,
            ("2,1") := 20,
            ("2,2") := 39,
            ("3,1") := 30
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 20,
            ("1,3") := 30,
            ("2,1") := 20,
            ("2,2") := 39,
            ("3,1") := 30
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 14, ("1,3") := 24, ("2,1") := 20, ("2,2") := 39, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 3, 2, 3, 2, 3, 2, 3 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 3, 2, 1, 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 3, 2, 3, 2, 3, 2, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 3, 2, 1, 1, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 20,
            ("1,2") := 50,
            ("1,3") := 70,
            ("2,1") := 40,
            ("2,2") := 100,
            ("3,1") := 70
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 25,
            ("1,2") := 50,
            ("1,3") := 80,
            ("2,1") := 50,
            ("2,2") := 100,
            ("3,1") := 80
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 25,
            ("1,2") := 50,
            ("1,3") := 80,
            ("2,1") := 50,
            ("2,2") := 100,
            ("3,1") := 80
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 20,
            ("1,2") := 40,
            ("1,3") := 70,
            ("2,1") := 50,
            ("2,2") := 100,
            ("3,1") := 70
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 5, 0, 5 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 5 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 5, 0, 5 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 5 ] )
      )
    )
  ]
);
