# 2S4-C2 (2S_4(C_2)): data/json/2S4-C2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "S4",
      ("element_order") := 8,
      ("inverse_class") := "bS43",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS4",
      ("element_order") := 8,
      ("inverse_class") := "S43",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S43",
      ("element_order") := 8,
      ("inverse_class") := "bS4",
      ("power_map") := "bC2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS43",
      ("element_order") := 8,
      ("inverse_class") := "S4",
      ("power_map") := "bC2"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B", "1E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C2", "bC2" ] ],
    ("rows") := [ [ "1E1h", "2E1h" ] ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1h", ("partner") := "2E1h" )
  ],
  ("frame") := "magnetic/S4-C2#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B", "1E1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "B", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2S4#",
    ("H") := "double/2C2#",
    ("abstract_type") := "double/2S4#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/S4-C2#",
    ("gap_smallgroup_id") := "double/2S4#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^d-4'",
    ("magnetic_type") := "III",
    ("node") := "n02",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2S_4(C_2)"
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3 ] ),
  ("representative") := 4,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "bC2", ("elements") := [ 3 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 4 ], ("sign") := -1 ),
    rec( ("class") := "bS4", ("elements") := [ 5 ], ("sign") := -1 ),
    rec( ("class") := "S43", ("elements") := [ 6 ], ("sign") := -1 ),
    rec( ("class") := "bS43", ("elements") := [ 7 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("irrep") := "1E1h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("irrep") := "1E3h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1 ),
      rec( ("1E1h") := 2 ),
      rec( ("1E1h") := 3 ),
      rec( ("1E1h") := 4 ),
      rec( ("1E1h") := 5 ),
      rec( ("1E1h") := 6 ),
      rec( ("1E1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1 ),
      rec( ("1E1h") := 2 ),
      rec( ("1E1h") := 3 ),
      rec( ("1E1h") := 4 ),
      rec( ("1E1h") := 5 ),
      rec( ("1E1h") := 6 ),
      rec( ("1E1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/S4-C2#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n03",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n03",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n03",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n03",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n03",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n02",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n03",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n03",
        ("class_size") := 1,
        ("covers") := [ "n02" ],
        ("id") := "n03",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n03",
        ("order") := 8,
        ("record") := "magnetic-double/2S4-C2#",
        ("symbol") := "2S_4(C_2)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C2#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/S4-C2#/corepresentations",
  ("vector_products") := "magnetic/S4-C2#/fusion"
);
