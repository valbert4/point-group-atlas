# 2C2v-C1v (2C_2v(C_1v)): data/json/2C2v-C1v.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "C2",
      ("element_order") := 2,
      ("inverse_class") := "C2",
      ("power_map") := "E"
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
    ("corepresentations") := [ "Ap", "App", "1E1h", "2E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1v#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 1, -1, E(4), -1*E(4) ], [ 1, -1, -1*E(4), E(4) ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "sv" ], [ "bsv" ] ],
    ("rows") := [ [ "1E1h" ], [ "2E1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1h"
    )
  ],
  ("frame") := "magnetic/C2v-C1v#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "Ap", "App", "1E1h", "2E1h" ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C2v#",
    ("H") := "double/2C1v#",
    ("abstract_type") := "Dih(8)",
    ("centralizer") := rec( ("normalizer_index") := 4, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/C2v-C1v#",
    ("gap_smallgroup_id") := [ 8, 3 ],
    ("hermann_mauguin") := "^dm'm2'",
    ("magnetic_type") := "III",
    ("node") := "n03",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_2h1'" ),
    ("symbol") := "2C_2v(C_1v)"
  ),
  ("level_operators") := [],
  ("monomorphism") := rec( ("map") := [ 0, 1, 4, 5 ] ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2, 3 ], ("sign") := -1 ),
    rec( ("class") := "sv", ("elements") := [ 4, 5 ], ("sign") := 1 ),
    rec( ("class") := "sd", ("elements") := [ 6, 7 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("irrep") := "E1h",
      ("terms") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1, ("2E1h") := 1 ),
      rec( ("1E1h") := 2, ("2E1h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3 ),
      rec( ("1E1h") := 4, ("2E1h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5 ),
      rec( ("1E1h") := 6, ("2E1h") := 6 ),
      rec( ("1E1h") := 7, ("2E1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1, ("2E1h") := 1 ),
      rec( ("1E1h") := 2, ("2E1h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3 ),
      rec( ("1E1h") := 4, ("2E1h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5 ),
      rec( ("1E1h") := 6, ("2E1h") := 6 ),
      rec( ("1E1h") := 7, ("2E1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C2v-C1v#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n04",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n06",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C1v#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C2v-C1v#/corepresentations",
  ("vector_products") := "magnetic/C2v-C1v#/fusion"
);
