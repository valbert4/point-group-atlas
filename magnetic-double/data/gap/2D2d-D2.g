# 2D2d-D2 (2D_2d(D_2)): data/json/2D2d-D2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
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
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sd",
      ("element_order") := 2,
      ("inverse_class") := "sd",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B1", "B2", "E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D2#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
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
            ("c") := "A",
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
            ("c") := "B1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D2#/clebsch_gordan/products/4/couplings/2",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2, 0, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C2" ], [ "C2p", "C2pp" ] ],
    ("rows") := [ [ "E1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(4) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    )
  ],
  ("frame") := "magnetic/D2d-D2#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B1", "B2", "E1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D2d#",
    ("H") := "double/2D2#",
    ("abstract_type") := "QD_16",
    ("centralizer") := rec( ("normalizer_index") := 8, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D2d-D2#",
    ("gap_smallgroup_id") := [ 16, 8 ],
    ("hermann_mauguin") := "^d-4'2m'",
    ("magnetic_type") := "III",
    ("node") := "n05",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_4h1'" ),
    ("symbol") := "2D_2d(D_2)"
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7 ] ),
  ("representative") := 8,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2, 3 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 4, 5, 6, 7 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 8, 10 ], ("sign") := -1 ),
    rec( ("class") := "bS4", ("elements") := [ 9, 11 ], ("sign") := -1 ),
    rec( ("class") := "sd", ("elements") := [ 12, 13, 14, 15 ], ("sign") := -1 )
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
    ("lattice") := "magnetic/D2d-D2#/subgroup_lattice",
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
        ("centralizer") := "n05",
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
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
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n06",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 2,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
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
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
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
        ("record") := "magnetic-double/2D2d-D2#",
        ("symbol") := "2D_2d(D_2)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D2#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D2d-D2#/corepresentations",
  ("vector_products") := "magnetic/D2d-D2#/fusion"
);
