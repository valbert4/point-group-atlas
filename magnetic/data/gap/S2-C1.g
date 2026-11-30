# S2-C1 (S_2(C_1)): data/json/S2-C1.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A" ],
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
            ("pointer") := "rotation/C1#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec( ("characters") := [ [ 1 ] ], ("classes") := [ [ "E" ] ], ("rows") := [ [ "A" ] ] ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n00" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/S2#",
    ("H") := "rotation/C1#",
    ("abstract_type") := "rotation/S2#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "Au",
        ("jahn") := "aV",
        ("properties") := [ "the toroidal moment" ],
        ("spaces") := [ "polar-1" ]
      ),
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
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "O(3)1'" ),
    ("gap_smallgroup_id") := "rotation/S2#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "-1'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C1#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/S2#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/S2#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C1#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n00",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "O(3)1'"
    ),
    ("preimage") := "magnetic-double/2S2-C1#",
    ("symbol") := "S_2(C_1)"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/S2#/subduction_basis",
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/0/Au"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/1/Au"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/2/Au"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/3/Au"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/4/Au"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/0/Au"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/1/Au"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/2/Au"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/g/table/3/Au"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/S2#/subduction_o3/parities/u/table/4/Au"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/C1#/invariants",
      ("axial_odd") := "rotation/S2#/invariants",
      ("polar_even") := "rotation/S2#/invariants",
      ("polar_odd") := "rotation/C1#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 9 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 30 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 63 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 36 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 90 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 30 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 100 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 90 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 63 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec(
          ("a") := 1,
          ("b") := 1,
          ("basis") := [
            rec( ("1,0,0;1,0,0") := 1 ),
            rec( ("1,0,0;0,1,0") := 1 ),
            rec( ("1,0,0;0,0,1") := 1 ),
            rec( ("0,1,0;1,0,0") := 1 ),
            rec( ("0,1,0;0,1,0") := 1 ),
            rec( ("0,1,0;0,0,1") := 1 ),
            rec( ("0,0,1;1,0,0") := 1 ),
            rec( ("0,0,1;0,1,0") := 1 ),
            rec( ("0,0,1;0,0,1") := 1 )
          ]
        ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec(
          ("a") := 1,
          ("b") := 3,
          ("basis") := [
            rec( ("1,0,0;3,0,0") := 1 ),
            rec( ("1,0,0;2,1,0") := 1 ),
            rec( ("1,0,0;2,0,1") := 1 ),
            rec( ("1,0,0;1,2,0") := 1 ),
            rec( ("1,0,0;1,1,1") := 1 ),
            rec( ("1,0,0;1,0,2") := 1 ),
            rec( ("1,0,0;0,3,0") := 1 ),
            rec( ("1,0,0;0,2,1") := 1 ),
            rec( ("1,0,0;0,1,2") := 1 ),
            rec( ("1,0,0;0,0,3") := 1 ),
            rec( ("0,1,0;3,0,0") := 1 ),
            rec( ("0,1,0;2,1,0") := 1 ),
            rec( ("0,1,0;2,0,1") := 1 ),
            rec( ("0,1,0;1,2,0") := 1 ),
            rec( ("0,1,0;1,1,1") := 1 ),
            rec( ("0,1,0;1,0,2") := 1 ),
            rec( ("0,1,0;0,3,0") := 1 ),
            rec( ("0,1,0;0,2,1") := 1 ),
            rec( ("0,1,0;0,1,2") := 1 ),
            rec( ("0,1,0;0,0,3") := 1 ),
            rec( ("0,0,1;3,0,0") := 1 ),
            rec( ("0,0,1;2,1,0") := 1 ),
            rec( ("0,0,1;2,0,1") := 1 ),
            rec( ("0,0,1;1,2,0") := 1 ),
            rec( ("0,0,1;1,1,1") := 1 ),
            rec( ("0,0,1;1,0,2") := 1 ),
            rec( ("0,0,1;0,3,0") := 1 ),
            rec( ("0,0,1;0,2,1") := 1 ),
            rec( ("0,0,1;0,1,2") := 1 ),
            rec( ("0,0,1;0,0,3") := 1 )
          ]
        ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        rec(
          ("a") := 2,
          ("b") := 2,
          ("basis") := [
            rec( ("2,0,0;2,0,0") := 1 ),
            rec( ("2,0,0;1,1,0") := 1 ),
            rec( ("2,0,0;1,0,1") := 1 ),
            rec( ("2,0,0;0,2,0") := 1 ),
            rec( ("2,0,0;0,1,1") := 1 ),
            rec( ("2,0,0;0,0,2") := 1 ),
            rec( ("1,1,0;2,0,0") := 1 ),
            rec( ("1,1,0;1,1,0") := 1 ),
            rec( ("1,1,0;1,0,1") := 1 ),
            rec( ("1,1,0;0,2,0") := 1 ),
            rec( ("1,1,0;0,1,1") := 1 ),
            rec( ("1,1,0;0,0,2") := 1 ),
            rec( ("1,0,1;2,0,0") := 1 ),
            rec( ("1,0,1;1,1,0") := 1 ),
            rec( ("1,0,1;1,0,1") := 1 ),
            rec( ("1,0,1;0,2,0") := 1 ),
            rec( ("1,0,1;0,1,1") := 1 ),
            rec( ("1,0,1;0,0,2") := 1 ),
            rec( ("0,2,0;2,0,0") := 1 ),
            rec( ("0,2,0;1,1,0") := 1 ),
            rec( ("0,2,0;1,0,1") := 1 ),
            rec( ("0,2,0;0,2,0") := 1 ),
            rec( ("0,2,0;0,1,1") := 1 ),
            rec( ("0,2,0;0,0,2") := 1 ),
            rec( ("0,1,1;2,0,0") := 1 ),
            rec( ("0,1,1;1,1,0") := 1 ),
            rec( ("0,1,1;1,0,1") := 1 ),
            rec( ("0,1,1;0,2,0") := 1 ),
            rec( ("0,1,1;0,1,1") := 1 ),
            rec( ("0,1,1;0,0,2") := 1 ),
            rec( ("0,0,2;2,0,0") := 1 ),
            rec( ("0,0,2;1,1,0") := 1 ),
            rec( ("0,0,2;1,0,1") := 1 ),
            rec( ("0,0,2;0,2,0") := 1 ),
            rec( ("0,0,2;0,1,1") := 1 ),
            rec( ("0,0,2;0,0,2") := 1 )
          ]
        ),
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec( ("3,0,0;1,0,0") := 1 ),
            rec( ("3,0,0;0,1,0") := 1 ),
            rec( ("3,0,0;0,0,1") := 1 ),
            rec( ("2,1,0;1,0,0") := 1 ),
            rec( ("2,1,0;0,1,0") := 1 ),
            rec( ("2,1,0;0,0,1") := 1 ),
            rec( ("2,0,1;1,0,0") := 1 ),
            rec( ("2,0,1;0,1,0") := 1 ),
            rec( ("2,0,1;0,0,1") := 1 ),
            rec( ("1,2,0;1,0,0") := 1 ),
            rec( ("1,2,0;0,1,0") := 1 ),
            rec( ("1,2,0;0,0,1") := 1 ),
            rec( ("1,1,1;1,0,0") := 1 ),
            rec( ("1,1,1;0,1,0") := 1 ),
            rec( ("1,1,1;0,0,1") := 1 ),
            rec( ("1,0,2;1,0,0") := 1 ),
            rec( ("1,0,2;0,1,0") := 1 ),
            rec( ("1,0,2;0,0,1") := 1 ),
            rec( ("0,3,0;1,0,0") := 1 ),
            rec( ("0,3,0;0,1,0") := 1 ),
            rec( ("0,3,0;0,0,1") := 1 ),
            rec( ("0,2,1;1,0,0") := 1 ),
            rec( ("0,2,1;0,1,0") := 1 ),
            rec( ("0,2,1;0,0,1") := 1 ),
            rec( ("0,1,2;1,0,0") := 1 ),
            rec( ("0,1,2;0,1,0") := 1 ),
            rec( ("0,1,2;0,0,1") := 1 ),
            rec( ("0,0,3;1,0,0") := 1 ),
            rec( ("0,0,3;0,1,0") := 1 ),
            rec( ("0,0,3;0,0,1") := 1 )
          ]
        )
      ]
    )
  ),
  ("level_operators") := [],
  ("orbifold") := rec(
    ("G") := "rotation/S2#/orbifold",
    ("H") := "rotation/C1#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/C1#/orbifold",
      ("axial_odd") := "rotation/S2#/orbifold",
      ("polar_even") := "rotation/S2#/orbifold",
      ("polar_odd") := "rotation/C1#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/S2#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "i", ("elements") := [ 1 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("irrep") := "Ag",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("irrep") := "Au",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("A") := 1 ),
      rec( ("A") := 3 ),
      rec( ("A") := 5 ),
      rec( ("A") := 7 ),
      rec( ("A") := 9 ),
      rec( ("A") := 11 ),
      rec( ("A") := 13 )
    ],
    ("u") := [
      rec( ("A") := 1 ),
      rec( ("A") := 3 ),
      rec( ("A") := 5 ),
      rec( ("A") := 7 ),
      rec( ("A") := 9 ),
      rec( ("A") := 11 ),
      rec( ("A") := 13 )
    ]
  ),
  ("subduction_o3") := "rotation/C1#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/S2#/subgroup_lattice",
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
        ("record") := "magnetic/S2-C1#",
        ("symbol") := "S_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "rotation/C1#/character_table/irreps"
);
