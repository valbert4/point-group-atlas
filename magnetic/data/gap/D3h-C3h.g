# D3h-C3h (D_3h(C_3h)): data/json/D3h-C3h.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "2E1p", "App", "1E1pp", "2E1pp" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "Ap",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "1E1p",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1p",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "App",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "1E1pp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "1E1p",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "2E1p",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "App",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "1E1pp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "2E1p",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "App",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "1E1pp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "App",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "1E1pp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "1E1pp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "2E1pp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C3h#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1 ],
      [ 1, E(3), -1+-1*E(3), 1, E(3), -1+-1*E(3) ],
      [ 1, -1+-1*E(3), E(3), 1, -1+-1*E(3), E(3) ],
      [ 1, 1, 1, -1, -1, -1 ],
      [ 1, E(3), -1+-1*E(3), -1, -1*E(3), 1+E(3) ],
      [ 1, -1+-1*E(3), E(3), -1, 1+E(3), -1*E(3) ]
    ],
    ("classes") := [ [ "E" ], [ "C3" ], [ "C32" ], [ "sh" ], [ "S3" ], [ "S35" ] ],
    ("rows") := [ [ "Ap" ], [ "1E1p" ], [ "2E1p" ], [ "App" ], [ "1E1pp" ], [ "2E1pp" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Ap"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E1p"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1p"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "App"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E1pp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1pp"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n07" ),
  ("fusion") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "2E1p", "App", "1E1pp", "2E1pp" ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "Ap",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "1E1p",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1p",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "App",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "1E1pp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "1E1p",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "2E1p",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "App",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "1E1pp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "2E1p",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "App",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "1E1pp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "App",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "1E1pp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "1E1pp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "2E1pp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D3h#",
    ("H") := "rotation/C3h#",
    ("abstract_type") := "rotation/D3h#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
      rec(
        ("irrep") := "A2pp",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2pp",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2p",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "A2p",
    ("centralizer") := rec( ("normalizer_index") := 6, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := "rotation/D3h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "-6m'2'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D6#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C6v#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D3h#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ E(12)+-1/2*E(12)^3, 1/2, 0 ], [ -1/2, E(12)+-1/2*E(12)^3, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D3h#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n07",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "D_6h1'" ),
    ("preimage") := "magnetic-double/2D3h-C3h#",
    ("symbol") := "D_3h(C_3h)",
    ("symmetry_number") := "rotation/D3h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D3h#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "Ap",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "1E1p",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2E1p",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "App",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "1E1pp",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "6" ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 6 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2E1pp",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "6" ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 6 ], ("numerator") := [ 1 ] )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/0/A1p"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/1/A1p"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/2/A1p"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/3/A1p"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/4/A1p"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/0/A1p"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/1/A1p"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/2/A1p"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/3/A1p"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/4/A1p"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/0/A2p"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/1/A2p"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/2/A2p"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/3/A2p"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/4/A2p"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/0/A2p"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/1/A2p"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/2/A2p"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/g/table/3/A2p"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D3h#/subduction_o3/parities/u/table/4/A2p"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D6#/invariants",
      ("axial_odd") := "rotation/C6v#/invariants",
      ("polar_even") := "rotation/D3h#/invariants",
      ("polar_odd") := "rotation/D3h#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 5 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 8 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 5 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec(
          ("a") := 1,
          ("b") := 2,
          ("basis") := [ rec( ("0,1,0;1,1,0") := -2, ("1,0,0;0,2,0") := -1, ("1,0,0;2,0,0") := 1 ) ]
        ),
        rec(
          ("a") := 1,
          ("b") := 3,
          ("basis") := [
            rec( ("0,1,0;1,1,1") := -2, ("1,0,0;0,2,1") := -1, ("1,0,0;2,0,1") := 1 ),
            rec( ("0,0,1;1,2,0") := -3, ("0,0,1;3,0,0") := 1 )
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
        "rotation/D3h#/invariants/vector_pairs/1/polynomials/4",
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec( ("1,2,0;0,0,1") := -3, ("3,0,0;0,0,1") := 1 ),
            rec( ("0,2,1;1,0,0") := -1, ("1,1,1;0,1,0") := -2, ("2,0,1;1,0,0") := 1 )
          ]
        )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D3h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D3h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 4 )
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
            ("basis") := [ rec( ("0,1,0;1,1,0") := -2, ("1,0,0;0,2,0") := -1, ("1,0,0;2,0,0") := 1 ) ]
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
            ("basis") := [ rec( ("0,2,0;0,1,0") := -1, ("1,1,0;1,0,0") := 2, ("2,0,0;0,1,0") := 1 ) ]
          ),
          "rotation/D3h#/invariants/vector_pairs/0/polynomials/4",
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
        ("counts") := "rotation/D3h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D3h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/D3h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;0,1,0") := 1, ("1,0,0;1,0,0") := 1 ), rec( ("0,0,1;0,0,1") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;0,2,0") := -1, ("0,1,0;2,0,0") := 1, ("1,0,0;1,1,0") := 2 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;0,3,0") := 1,
                ("0,1,0;2,1,0") := 1,
                ("1,0,0;1,2,0") := 1,
                ("1,0,0;3,0,0") := 1
              ),
              rec( ("0,1,0;0,1,2") := 1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,0,1;0,2,1") := 1, ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("0,2,0;0,1,0") := -1, ("1,1,0;1,0,0") := 2, ("2,0,0;0,1,0") := 1 ) ]
          ),
          "rotation/D3h#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;0,1,0") := 1,
                ("1,2,0;1,0,0") := 1,
                ("2,1,0;0,1,0") := 1,
                ("3,0,0;1,0,0") := 1
              ),
              rec( ("0,2,1;0,0,1") := 1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1, ("1,0,2;1,0,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D3h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;0,2,0") := -1, ("0,1,0;2,0,0") := 1, ("1,0,0;1,1,0") := 2 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("0,1,0;1,1,1") := -2, ("1,0,0;0,2,1") := -1, ("1,0,0;2,0,1") := 1 ),
              rec( ("0,0,1;1,2,0") := -3, ("0,0,1;3,0,0") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,1;1,0,0") := -1, ("1,0,1;0,1,0") := 1 ) ]
          ),
          "rotation/D3h#/invariants/vector_pairs/1/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("1,2,0;0,0,1") := -3, ("3,0,0;0,0,1") := 1 ),
              rec( ("0,2,1;1,0,0") := -1, ("1,1,1;0,1,0") := -2, ("2,0,1;1,0,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 8 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 5 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;0,2,0") := -1, ("0,1,0;2,0,0") := 1, ("1,0,0;1,1,0") := 2 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("0,1,0;0,2,1") := -1, ("0,1,0;2,0,1") := 1, ("1,0,0;1,1,1") := 2 ),
              rec( ("0,0,1;0,3,0") := -1, ("0,0,1;2,1,0") := 3 )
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
          "rotation/D3h#/invariants/vector_pairs/1/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("0,3,0;0,0,1") := -1, ("2,1,0;0,0,1") := 3 ),
              rec( ("0,2,1;0,1,0") := -1, ("1,1,1;1,0,0") := 2, ("2,0,1;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D3h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D3h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 4 )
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
          "rotation/D3h#/invariants/vector_pairs/2/polynomials/4",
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
        ("counts") := "rotation/C6v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C6v#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D3h-C3h.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Ap",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E1p",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E1p",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "App",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E1pp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E1pp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 3 ),
            rec( ("irrep") := "E1p", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1pp", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 7,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 1, 6, 6, 7 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 3, 3, 8 ] ),
          ("magnetic") := rec( ("count") := [ 0, 5, 3, 6, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 3, 6, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 3, 1, 3, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 2, 3, 1, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 5, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 3, 5 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 5 ),
            rec( ("irrep") := "E1p", ("multiplicity") := 4 ),
            rec( ("irrep") := "A1pp", ("multiplicity") := 2 ),
            rec( ("irrep") := "A2pp", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1pp", ("multiplicity") := 4 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 13,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 6, 13, 15, 21 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 4, 10, 12, 19 ] ),
          ("magnetic") := rec( ("count") := [ 2, 9, 10, 17, 19 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 6, 8, 15, 16 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 5, 1, 7, 2, 6, 2, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 2, 2, 6, 2, 7, 1, 5 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 2, 7, 1, 7, 2, 6 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 0, 6, 2, 7, 1, 7, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("orbifold") := rec(
    ("G") := "rotation/D3h#/orbifold",
    ("H") := "rotation/C3h#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/D6#/orbifold",
      ("axial_odd") := "rotation/C6v#/orbifold",
      ("polar_even") := "rotation/D3h#/orbifold",
      ("polar_odd") := "rotation/D3h#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/D3h#/permutation_representations",
  ("representative") := 3,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 1, 2 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 3, 4, 5 ], ("sign") := -1 ),
    rec( ("class") := "sh", ("elements") := [ 6 ], ("sign") := 1 ),
    rec( ("class") := "S3", ("elements") := [ 7, 8 ], ("sign") := 1 ),
    rec( ("class") := "sv", ("elements") := [ 9, 10, 11 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ap",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1p",
      ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ap",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2p",
      ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1p",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E1p",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1p",
      ("terms") := [
        rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "App",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1pp",
      ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "App",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2pp",
      ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1pp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E1pp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1pp",
      ("terms") := [
        rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 )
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
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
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
          ("J") := 4,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 2 ),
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
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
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
          ("J") := 6,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 2 ),
          ("kappa") := 3,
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 2 ),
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
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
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
          ("J") := 8,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 2 ),
          ("kappa") := 3,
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1p", ("kappa") := 2 ),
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
          ("corepresentation") := "Ap",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2p", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 10 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1p",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1p", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -10 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 1 ),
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
          ("J") := 10,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 1 ),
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
          ("J") := 10,
          ("corepresentation") := "App",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2pp", ("kappa") := 2 ),
          ("kappa") := 4,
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
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2E1pp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1pp", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ) ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/D3h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E1p") := 0, ("1E1pp") := 0, ("2E1p") := 0, ("2E1pp") := 0, ("Ap") := 1, ("App") := 0 ),
      rec( ("1E1p") := 0, ("1E1pp") := 1, ("2E1p") := 0, ("2E1pp") := 1, ("Ap") := 1, ("App") := 0 ),
      rec( ("1E1p") := 1, ("1E1pp") := 1, ("2E1p") := 1, ("2E1pp") := 1, ("Ap") := 1, ("App") := 0 ),
      rec( ("1E1p") := 1, ("1E1pp") := 1, ("2E1p") := 1, ("2E1pp") := 1, ("Ap") := 1, ("App") := 2 ),
      rec( ("1E1p") := 2, ("1E1pp") := 1, ("2E1p") := 2, ("2E1pp") := 1, ("Ap") := 1, ("App") := 2 ),
      rec( ("1E1p") := 2, ("1E1pp") := 2, ("2E1p") := 2, ("2E1pp") := 2, ("Ap") := 1, ("App") := 2 ),
      rec( ("1E1p") := 2, ("1E1pp") := 2, ("2E1p") := 2, ("2E1pp") := 2, ("Ap") := 3, ("App") := 2 )
    ],
    ("u") := [
      rec( ("1E1p") := 0, ("1E1pp") := 0, ("2E1p") := 0, ("2E1pp") := 0, ("Ap") := 0, ("App") := 1 ),
      rec( ("1E1p") := 1, ("1E1pp") := 0, ("2E1p") := 1, ("2E1pp") := 0, ("Ap") := 0, ("App") := 1 ),
      rec( ("1E1p") := 1, ("1E1pp") := 1, ("2E1p") := 1, ("2E1pp") := 1, ("Ap") := 0, ("App") := 1 ),
      rec( ("1E1p") := 1, ("1E1pp") := 1, ("2E1p") := 1, ("2E1pp") := 1, ("Ap") := 2, ("App") := 1 ),
      rec( ("1E1p") := 1, ("1E1pp") := 2, ("2E1p") := 1, ("2E1pp") := 2, ("Ap") := 2, ("App") := 1 ),
      rec( ("1E1p") := 2, ("1E1pp") := 2, ("2E1p") := 2, ("2E1pp") := 2, ("Ap") := 2, ("App") := 1 ),
      rec( ("1E1p") := 2, ("1E1pp") := 2, ("2E1p") := 2, ("2E1pp") := 2, ("Ap") := 2, ("App") := 3 )
    ]
  ),
  ("subduction_o3") := "rotation/C3h#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/D3h#/subgroup_lattice",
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
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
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
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("record") := "rotation/C3h#",
        ("symbol") := "C_3h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("record") := "magnetic/D3h-C3h#",
        ("symbol") := "D_3h(C_3h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Ap",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1p",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1p",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "App",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1pp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1pp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "rotation/C3h#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Ap",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1p",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E1p",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "App",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1pp",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E1pp",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 19, ("1,3") := 21, ("2,1") := 11, ("2,2") := 36, ("3,1") := 21 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 19,
            ("1,3") := 27,
            ("2,1") := 19,
            ("2,2") := 36,
            ("3,1") := 27
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 11, ("1,3") := 21, ("2,1") := 19, ("2,2") := 36, ("3,1") := 21 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 11, ("1,3") := 21, ("2,1") := 11, ("2,2") := 36, ("3,1") := 21 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 3, 2, 3, 1, 1, 3, 2, 3 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 3, 2, 1, 0, 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 3, 1, 3, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 3, 1, 3, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 18,
            ("1,2") := 43,
            ("1,3") := 62,
            ("2,1") := 37,
            ("2,2") := 86,
            ("3,1") := 62
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 22,
            ("1,2") := 43,
            ("1,3") := 68,
            ("2,1") := 43,
            ("2,2") := 86,
            ("3,1") := 68
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 18,
            ("1,2") := 37,
            ("1,3") := 62,
            ("2,1") := 43,
            ("2,2") := 86,
            ("3,1") := 62
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 17,
            ("1,2") := 37,
            ("1,3") := 58,
            ("2,1") := 37,
            ("2,2") := 86,
            ("3,1") := 58
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 5, 4, 8, 8, 8, 8, 4, 5 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 4, 4, 4, 4, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 1, 7, 2, 6, 2, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 1, 7, 2, 6, 2, 2 ] )
      )
    )
  ]
);
