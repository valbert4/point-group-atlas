# 2D2d-C2v (2D_2d(C_2v)): data/json/2D2d-C2v.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "C2p",
      ("element_order") := 2,
      ("inverse_class") := "C2p",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S4",
      ("element_order") := 8,
      ("inverse_class") := "bS4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS4",
      ("element_order") := 8,
      ("inverse_class") := "S4",
      ("power_map") := "C2"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2v#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2v#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "A2",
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
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2v#/clebsch_gordan/products/4/couplings/2",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2, 0, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C2" ], [ "sv", "sd" ] ],
    ("rows") := [ [ "E1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1, 0 ], [ 0, E(4) ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    )
  ],
  ("frame") := "magnetic/D2d-C2v#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "E1h" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D2d#",
    ("H") := "double/2C2v#",
    ("abstract_type") := "QD_16",
    ("centralizer") := rec( ("normalizer_index") := 8, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D2d-C2v#",
    ("gap_smallgroup_id") := [ 16, 8 ],
    ("hermann_mauguin") := "^d-4'2'm",
    ("magnetic_type") := "III",
    ("node") := "n07",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_4h1'" ),
    ("symbol") := "2D_2d(C_2v)"
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3, 13, 12, 14, 15 ] ),
  ("representative") := 4,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2, 3 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 4, 5, 6, 7 ], ("sign") := -1 ),
    rec( ("class") := "S4", ("elements") := [ 8, 10 ], ("sign") := -1 ),
    rec( ("class") := "bS4", ("elements") := [ 9, 11 ], ("sign") := -1 ),
    rec( ("class") := "sd", ("elements") := [ 12, 13, 14, 15 ], ("sign") := 1 )
  ],
  ("splitting") := [
    rec(
      ("irrep") := "E1h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("irrep") := "E3h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1h") := 1 ),
      rec( ("E1h") := 2 ),
      rec( ("E1h") := 3 ),
      rec( ("E1h") := 4 ),
      rec( ("E1h") := 5 ),
      rec( ("E1h") := 6 ),
      rec( ("E1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1h") := 1 ),
      rec( ("E1h") := 2 ),
      rec( ("E1h") := 3 ),
      rec( ("E1h") := 4 ),
      rec( ("E1h") := 5 ),
      rec( ("E1h") := 6 ),
      rec( ("E1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D2d-C2v#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n04",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n03",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 2,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n06",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 2,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n03" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "magnetic-double/2S4-C2#",
        ("symbol") := "2S_4(C_2)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n03", "n05" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n07", "n08" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 16,
        ("record") := "magnetic-double/2D2d-C2v#",
        ("symbol") := "2D_2d(C_2v)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C2v#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D2d-C2v#/corepresentations",
  ("vector_products") := "magnetic/D2d-C2v#/fusion"
);
