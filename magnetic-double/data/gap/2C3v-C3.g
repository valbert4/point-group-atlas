# 2C3v-C3 (2C_3v(C_3)): data/json/2C3v-C3.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "sv",
      ("element_order") := 2,
      ("inverse_class") := "sv",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bsv",
      ("element_order") := 2,
      ("inverse_class") := "bsv",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E1", "2E1", "A3h", "1E1h", "2E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A3h",
        ("couplings") := [
          rec(
            ("c") := "A3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "A3h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "A3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "A3h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "A3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "A3h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, -1, -1, 1, -1, 1 ],
      [ 1, -1, 1+E(3), -1+-1*E(3), -1*E(3), E(3) ],
      [ 1, -1, -1*E(3), E(3), 1+E(3), -1+-1*E(3) ]
    ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C3" ], [ "bC3" ], [ "C32" ], [ "bC32" ] ],
    ("rows") := [ [ "A3h" ], [ "1E1h" ], [ "2E1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A3h"
    ),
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
  ("frame") := "magnetic/C3v-C3#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E1", "2E1", "A3h", "1E1h", "2E1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A3h",
        ("terms") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "A3h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "A3h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "A3h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A3h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C3v#",
    ("H") := "double/2C3#",
    ("abstract_type") := "Dih(12)",
    ("centralizer") := rec( ("normalizer_index") := 12, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/C3v-C3#",
    ("gap_smallgroup_id") := [ 12, 4 ],
    ("hermann_mauguin") := "^d3m'",
    ("magnetic_type") := "III",
    ("node") := "n04",
    ("normalizer") := rec( ("index") := 8, ("symbol") := "2D_6h1'" ),
    ("symbol") := "2C_3v(C_3)"
  ),
  ("level_operators") := [],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3, 4, 5 ] ),
  ("representative") := 6,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "sv", ("elements") := [ 6, 8, 10 ], ("sign") := -1 ),
    rec( ("class") := "bsv", ("elements") := [ 7, 9, 11 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("irrep") := "E1h",
      ("terms") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("irrep") := "1E3h",
      ("terms") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 2 ) ]
    )
  ],
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1, ("2E1h") := 1, ("A3h") := 0 ),
      rec( ("1E1h") := 1, ("2E1h") := 1, ("A3h") := 2 ),
      rec( ("1E1h") := 2, ("2E1h") := 2, ("A3h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3, ("A3h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3, ("A3h") := 4 ),
      rec( ("1E1h") := 4, ("2E1h") := 4, ("A3h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5, ("A3h") := 4 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1, ("2E1h") := 1, ("A3h") := 0 ),
      rec( ("1E1h") := 1, ("2E1h") := 1, ("A3h") := 2 ),
      rec( ("1E1h") := 2, ("2E1h") := 2, ("A3h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3, ("A3h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3, ("A3h") := 4 ),
      rec( ("1E1h") := 4, ("2E1h") := 4, ("A3h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5, ("A3h") := 4 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C3v-C3#/subgroup_lattice",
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
        ("class_size") := 3,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 3,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 3,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n05", "n06", "n07", "n08" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A3h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C3#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C3v-C3#/corepresentations",
  ("vector_products") := "magnetic/C3v-C3#/fusion"
);
