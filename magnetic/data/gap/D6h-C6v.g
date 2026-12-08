# D6h-C6v (D_6h(C_6v)): data/json/D6h-C6v.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "A1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "A2",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "A2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/18/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/18/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/19/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/19/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/20/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6v#/clebsch_gordan/products/20/couplings/2",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1 ],
      [ 1, 1, 1, 1, -1, -1 ],
      [ 1, -1, 1, -1, 1, -1 ],
      [ 1, -1, 1, -1, -1, 1 ],
      [ 2, 1, -1, -2, 0, 0 ],
      [ 2, -1, -1, 2, 0, 0 ]
    ],
    ("classes") := [ [ "E" ], [ "C6" ], [ "C3" ], [ "C2" ], [ "sv" ], [ "sd" ] ],
    ("rows") := [ [ "A1" ], [ "A2" ], [ "B1" ], [ "B2" ], [ "E1" ], [ "E2" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A1"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A2"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "B1"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "B2"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1, 0 ], [ 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1, 0 ], [ 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E2"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n26" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "A1",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "A2",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "A2",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E2",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E2",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D6h#",
    ("H") := "rotation/C6v#",
    ("abstract_type") := "rotation/D6h#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aV",
        ("properties") := [ "the toroidal moment" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      )
    ],
    ("antiunitary_character") := "A2u",
    ("centralizer") := rec( ("normalizer_index") := 12, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := "rotation/D6h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "6/m'mm",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D6#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D6h#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D6h#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C6v#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n26",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "D_12h1'" ),
    ("preimage") := "magnetic-double/2D6h-C6v#",
    ("symbol") := "D_6h(C_6v)",
    ("symmetry_number") := "rotation/D6h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D6h#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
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
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "B2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E1",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "6,0" ),
              rec( ("e") := 1, ("exponents") := "0,6" )
            ],
            ("degree") := 6
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/C6v#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          ("numerator") := "rotation/C6v#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E2",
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
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/C6v#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          ("numerator") := "rotation/C6v#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/4/A1g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/4/A1g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/0/A2u"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/1/A2u"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/2/A2u"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/3/A2u"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/4/A2u"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/0/A2u"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/1/A2u"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/2/A2u"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/g/table/3/A2u"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D6h#/subduction_o3/parities/u/table/4/A2u"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D6#/invariants",
      ("axial_odd") := "rotation/D6h#/invariants",
      ("polar_even") := "rotation/D6h#/invariants",
      ("polar_odd") := "rotation/C6v#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 4 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 7 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 4 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec(
          ("a") := 1,
          ("b") := 1,
          ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
        ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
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
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/D6h#/invariants/vector_pairs/1/polynomials/4",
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
        ("counts") := "rotation/D6h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D6h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/D6h#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D6h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D6h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C6v#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C6v#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C6v#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C6v#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 5 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 7 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/D6h#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D6h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D6h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 11 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 11 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/D6h#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D6h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/D6h#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D6h-C6v.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 1, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E2",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 1, 4, 1, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 2, 2, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 2, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 3, 1, 4, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 1, 2, 0, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 1, 1, 0, 2, 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 2, 0, 1, 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 3, 1, 1, 0, 2, 2 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 3 ),
            rec( ("irrep") := "B1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 3 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 2 ),
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 2, 8, 5, 13 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 2, 5, 7, 8 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 5, 7, 10 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 5, 3, 10, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 3, 2, 5, 3, 5, 3, 2, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 2, 3, 5, 3, 5, 2, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 4, 5, 3, 5, 3, 5 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 5, 3, 5, 3, 5, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E2",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 1 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/D6h#/orbifold",
    ("H") := "rotation/C6v#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/D6#/orbifold",
      ("axial_odd") := "rotation/D6h#/orbifold",
      ("polar_even") := "rotation/D6h#/orbifold",
      ("polar_odd") := "rotation/C6v#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/D6h#/permutation_representations",
  ("representative") := 6,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C6", ("elements") := [ 1, 2 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 3, 4 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 5 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 6, 7, 8 ], ("sign") := -1 ),
    rec( ("class") := "C2pp", ("elements") := [ 9, 10, 11 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 12 ], ("sign") := -1 ),
    rec( ("class") := "sh", ("elements") := [ 13 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 14, 15 ], ("sign") := -1 ),
    rec( ("class") := "S3", ("elements") := [ 16, 17 ], ("sign") := -1 ),
    rec( ("class") := "sv", ("elements") := [ 18, 19, 20 ], ("sign") := 1 ),
    rec( ("class") := "sd", ("elements") := [ 21, 22, 23 ], ("sign") := 1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1g",
      ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2g",
      ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "B2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "B1g",
      ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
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
      ("irrep") := "B2g",
      ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1g",
      ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E2",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E2g",
      ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1u",
      ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2u",
      ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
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
      ("irrep") := "B1u",
      ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "B2",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "B2u",
      ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1u",
      ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E2",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E2u",
      ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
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
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2g", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1g", ("kappa") := 1 ),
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
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 2 ),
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
          ("corepresentation") := "A2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2g", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1g", ("kappa") := 1 ),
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
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "A2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 2 ),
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
          ("corepresentation") := "A2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2g", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1g", ("kappa") := 1 ),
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
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "A2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1u", ("kappa") := 1 ),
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
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1u", ("kappa") := 2 ),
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1u", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2u", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 2 ),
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
          ("corepresentation") := "A2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2g", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("from") := rec( ("irrep") := "B2g", ("kappa") := 1 ),
          ("kappa") := 1,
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
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2g", ("kappa") := 2 ),
          ("kappa") := 2,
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1g", ("kappa") := 1 ),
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
          ("corepresentation") := "B2",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1g", ("kappa") := 2 ),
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
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1g", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("m") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "E2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E2g", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 10 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -10 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/D6h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 0, ("B2") := 0, ("E1") := 0, ("E2") := 0 ),
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 0, ("B2") := 0, ("E1") := 1, ("E2") := 0 ),
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 0, ("B2") := 0, ("E1") := 1, ("E2") := 1 ),
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 1, ("B2") := 1, ("E1") := 1, ("E2") := 1 ),
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 1, ("B2") := 1, ("E1") := 1, ("E2") := 2 ),
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 1, ("B2") := 1, ("E1") := 2, ("E2") := 2 ),
      rec( ("A1") := 2, ("A2") := 1, ("B1") := 1, ("B2") := 1, ("E1") := 2, ("E2") := 2 )
    ],
    ("u") := [
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 0, ("B2") := 0, ("E1") := 0, ("E2") := 0 ),
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 0, ("B2") := 0, ("E1") := 1, ("E2") := 0 ),
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 0, ("B2") := 0, ("E1") := 1, ("E2") := 1 ),
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 1, ("B2") := 1, ("E1") := 1, ("E2") := 1 ),
      rec( ("A1") := 0, ("A2") := 1, ("B1") := 1, ("B2") := 1, ("E1") := 1, ("E2") := 2 ),
      rec( ("A1") := 1, ("A2") := 0, ("B1") := 1, ("B2") := 1, ("E1") := 2, ("E2") := 2 ),
      rec( ("A1") := 1, ("A2") := 2, ("B1") := 1, ("B2") := 1, ("E1") := 2, ("E2") := 2 )
    ]
  ),
  ("subduction_o3") := "rotation/C6v#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/D6h#/subgroup_lattice",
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
        ("record") := "magnetic/S2-C1#",
        ("symbol") := "S_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("record") := "magnetic/C2h-C2#",
        ("symbol") := "C_2h(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("record") := "rotation/C2v#",
        ("symbol") := "C_2v"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("record") := "magnetic/C2h-C1v#",
        ("symbol") := "C_2h(C_1v)",
        ("unitary") := rec( ("member") := 1, ("node") := "n07" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n06" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("record") := "magnetic/C2h-C1v#",
        ("symbol") := "C_2h(C_1v)",
        ("unitary") := rec( ("member") := 2, ("node") := "n06" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("record") := "magnetic/S6-C3#",
        ("symbol") := "S_6(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("record") := "magnetic/C3h-C3#",
        ("symbol") := "C_3h(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("record") := "rotation/C3v#",
        ("symbol") := "C_3v"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("record") := "rotation/C3v#",
        ("symbol") := "C_3v"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("record") := "magnetic/D2h-C2v#",
        ("symbol") := "D_2h(C_2v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n11" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("record") := "magnetic/D6-C6#",
        ("symbol") := "D_6(C_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n16" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("record") := "magnetic/C6h-C6#",
        ("symbol") := "C_6h(C_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n16" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n26",
        ("record") := "rotation/C6v#",
        ("symbol") := "C_6v"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n27",
        ("record") := "magnetic/D3d-C3v#",
        ("symbol") := "D_3d(C_3v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n22" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("record") := "magnetic/D3h-C3v#",
        ("symbol") := "D_3h(C_3v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n21" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("record") := "magnetic/D3d-C3v#",
        ("symbol") := "D_3d(C_3v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n21" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("record") := "magnetic/D3h-C3v#",
        ("symbol") := "D_3h(C_3v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n22" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("record") := "magnetic/D6h-C6v#",
        ("symbol") := "D_6h(C_6v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n26" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "B1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "B2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E2",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/C6v#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 1, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 3, ("2,2") := 12, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 5, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 1, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 3, ("2,2") := 12, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 5, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 7, ("1,3") := 14, ("2,1") := 5, ("2,2") := 24, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 7, ("1,3") := 18, ("2,1") := 7, ("2,2") := 24, ("3,1") := 18 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 12, ("1,3") := 9, ("2,1") := 7, ("2,2") := 24, ("3,1") := 9 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 7, ("2,1") := 12, ("2,2") := 24, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 1, 2, 1, 1, 2, 1, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 2, 2, 0, 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 1, 2, 0, 1, 1, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 2, 1, 1, 0, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 18,
            ("1,3") := 35,
            ("2,1") := 14,
            ("2,2") := 52,
            ("3,1") := 35
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 13,
            ("1,2") := 18,
            ("1,3") := 41,
            ("2,1") := 18,
            ("2,2") := 52,
            ("3,1") := 41
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 25, ("1,3") := 27, ("2,1") := 18, ("2,2") := 52, ("3,1") := 27 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 14, ("1,3") := 23, ("2,1") := 25, ("2,2") := 52, ("3,1") := 23 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 3, 2, 2, 3 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 3, 4, 5, 3, 5, 3, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 3, 2, 5, 3, 5, 3, 2, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 3, 2 ] )
      )
    )
  ]
);
