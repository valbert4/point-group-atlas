(* D9h (D_9h): data/json/D9h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3t = <|
  "cartesian_tensors" -> <|
    "functions" -> {
      <|
        "J" -> 0,
        "irreps" -> {"A1p"},
        "kind" -> "polar",
        "name" -> "s",
        "poly" -> <|"0,0,0" -> 1|>,
        "set" -> "s",
        "single_irrep" -> True,
        "space" -> "polar-0"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1p"},
        "kind" -> "polar",
        "name" -> "p_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1p"},
        "kind" -> "polar",
        "name" -> "p_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"A2pp"},
        "kind" -> "polar",
        "name" -> "p_z",
        "poly" -> <|"0,0,1" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"A1p"},
        "kind" -> "polar",
        "name" -> "d_z2",
        "poly" -> <|"0,0,2" -> 2, "0,2,0" -> -1, "2,0,0" -> -1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E2p"},
        "kind" -> "polar",
        "name" -> "d_x2-y2",
        "poly" -> <|"0,2,0" -> -1, "2,0,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E2p"},
        "kind" -> "polar",
        "name" -> "d_xy",
        "poly" -> <|"1,1,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E1pp"},
        "kind" -> "polar",
        "name" -> "d_yz",
        "poly" -> <|"0,1,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E1pp"},
        "kind" -> "polar",
        "name" -> "d_zx",
        "poly" -> <|"1,0,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"A2pp"},
        "kind" -> "polar",
        "name" -> "f_z3",
        "poly" -> <|"0,0,3" -> 2, "0,2,1" -> -3, "2,0,1" -> -3|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E1p"},
        "kind" -> "polar",
        "name" -> "f_xz2",
        "poly" -> <|"1,0,2" -> 4, "1,2,0" -> -1, "3,0,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E1p"},
        "kind" -> "polar",
        "name" -> "f_yz2",
        "poly" -> <|"0,1,2" -> 4, "0,3,0" -> -1, "2,1,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E2pp"},
        "kind" -> "polar",
        "name" -> "f_z(x2-y2)",
        "poly" -> <|"0,2,1" -> -1, "2,0,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E2pp"},
        "kind" -> "polar",
        "name" -> "f_xyz",
        "poly" -> <|"1,1,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E3p"},
        "kind" -> "polar",
        "name" -> "f_x(x2-3y2)",
        "poly" -> <|"1,2,0" -> -3, "3,0,0" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E3p"},
        "kind" -> "polar",
        "name" -> "f_y(3x2-y2)",
        "poly" -> <|"0,3,0" -> -1, "2,1,0" -> 3|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1pp"},
        "kind" -> "axial",
        "name" -> "R_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> True,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1pp"},
        "kind" -> "axial",
        "name" -> "R_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> True,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"A2p"},
        "kind" -> "axial",
        "name" -> "R_z",
        "poly" -> <|"0,0,1" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> True,
        "space" -> "axial-1"
      |>
    },
    "spaces" -> {
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 1,
        "harmonic_dim" -> 1,
        "id" -> "polar-0",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 1|>,
        "rank" -> 0
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"1,0,0" -> 1|>, <|"0,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A2pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "polar-1",
        "kind" -> "polar",
        "multiplicities" -> <|"A2pp" -> 1, "E1p" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "2,0,0" -> 1|>, <|"1,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"1,0,1" -> 1|>, <|"0,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "polar-2",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 2, "E1pp" -> 1, "E2p" -> 1|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"1,2,0" -> 1, "3,0,0" -> 1|>,
              <|"0,3,0" -> 1, "2,1,0" -> 1|>,
              <|"1,0,2" -> 1|>,
              <|"0,1,2" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E1p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,2,0" -> -3, "3,0,0" -> 1|>, <|"0,3,0" -> -1, "2,1,0" -> 3|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2pp",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "2,0,1" -> 1|>, <|"1,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "polar-3",
        "kind" -> "polar",
        "multiplicities" -> <|"A2pp" -> 2, "E1p" -> 2, "E2pp" -> 1, "E3p" -> 1|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"0,4,0" -> 1, "2,2,0" -> 2, "4,0,0" -> 1|>,
              <|"0,2,2" -> 1, "2,0,2" -> 1|>,
              <|"0,0,4" -> 1|>
            },
            "dim" -> 3,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"0,4,0" -> -1, "4,0,0" -> 1|>,
              <|"1,3,0" -> 1, "3,1,0" -> 1|>,
              <|"0,2,2" -> -1, "2,0,2" -> 1|>,
              <|"1,1,2" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,4,0" -> 1, "2,2,0" -> -6, "4,0,0" -> 1|>, <|"1,3,0" -> -1, "3,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E4p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"1,2,1" -> 1, "3,0,1" -> 1|>,
              <|"0,3,1" -> 1, "2,1,1" -> 1|>,
              <|"1,0,3" -> 1|>,
              <|"0,1,3" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,2,1" -> -3, "3,0,1" -> 1|>, <|"0,3,1" -> -1, "2,1,1" -> 3|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 15,
        "harmonic_dim" -> 9,
        "id" -> "polar-4",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 3, "E1pp" -> 2, "E2p" -> 2, "E3pp" -> 1, "E4p" -> 1|>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A2p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"1,0,0" -> 1|>, <|"0,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "axial-1",
        "kind" -> "axial",
        "multiplicities" -> <|"A2p" -> 1, "E1pp" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"1,0,1" -> 1|>, <|"0,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A1pp",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "2,0,0" -> 1|>, <|"1,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "axial-2",
        "kind" -> "axial",
        "multiplicities" -> <|"A1pp" -> 2, "E1p" -> 1, "E2pp" -> 1|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "2,0,1" -> 1|>, <|"1,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"1,2,0" -> 1, "3,0,0" -> 1|>,
              <|"0,3,0" -> 1, "2,1,0" -> 1|>,
              <|"1,0,2" -> 1|>,
              <|"0,1,2" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,2,0" -> -3, "3,0,0" -> 1|>, <|"0,3,0" -> -1, "2,1,0" -> 3|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "axial-3",
        "kind" -> "axial",
        "multiplicities" -> <|"A2p" -> 2, "E1pp" -> 2, "E2p" -> 1, "E3pp" -> 1|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"11" -> 2, "22" -> 2, "66" -> 1|>,
              <|"12" -> 2, "66" -> -1|>,
              <|"13" -> 1, "23" -> 1|>,
              <|"33" -> 1|>,
              <|"44" -> 1, "55" -> 1|>
            },
            "dim" -> 5,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> -1|>,
              <|"13" -> 1, "23" -> -1|>,
              <|"16" -> 1, "26" -> 1|>,
              <|"36" -> 1|>,
              <|"44" -> 1, "55" -> -1|>,
              <|"45" -> 1|>
            },
            "dim" -> 6,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {<|"11" -> 1, "12" -> -1, "22" -> 1, "66" -> -1|>, <|"16" -> 1, "26" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E4p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "56" -> -1|>,
              <|"15" -> 2, "46" -> 1|>,
              <|"24" -> 2, "56" -> 1|>,
              <|"25" -> 2, "46" -> -1|>,
              <|"34" -> 1|>,
              <|"35" -> 1|>
            },
            "dim" -> 6,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {<|"14" -> 1, "24" -> -1, "56" -> 1|>, <|"15" -> 1, "25" -> -1, "46" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 21,
        "id" -> "elastic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 5, "E1pp" -> 3, "E2p" -> 3, "E3pp" -> 1, "E4p" -> 1|>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"11" -> 1, "26" -> 1|>,
              <|"12" -> 1, "26" -> -1|>,
              <|"13" -> 1|>,
              <|"16" -> 1, "22" -> 1|>,
              <|"21" -> 1, "22" -> 1|>,
              <|"23" -> 1|>,
              <|"34" -> 1|>,
              <|"35" -> 1|>
            },
            "dim" -> 8,
            "field" -> "Q",
            "irrep" -> "E1p",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {<|"11" -> 1, "12" -> -1, "26" -> -2|>, <|"16" -> 2, "21" -> 1, "22" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"14" -> 1, "25" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A1pp",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"15" -> 1, "24" -> 1|>, <|"31" -> 1, "32" -> 1|>, <|"33" -> 1|>},
            "dim" -> 3,
            "field" -> "Q",
            "irrep" -> "A2pp",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"14" -> 1, "25" -> 1|>,
              <|"15" -> 1, "24" -> -1|>,
              <|"31" -> 1, "32" -> -1|>,
              <|"36" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E2pp",
            "multiplicity" -> 2
          |>
        },
        "dim" -> 18,
        "id" -> "piezoelectric",
        "kind" -> "polar",
        "multiplicities" -> <|"A1pp" -> 1, "A2pp" -> 3, "E1p" -> 4, "E2pp" -> 2, "E3p" -> 1|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"41" -> 1, "52" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"13" -> 1, "23" -> 1|>, <|"33" -> 1|>, <|"42" -> 1, "51" -> 1|>},
            "dim" -> 3,
            "field" -> "Q",
            "irrep" -> "A2p",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"13" -> 1, "23" -> -1|>,
              <|"41" -> 1, "52" -> 1|>,
              <|"42" -> 1, "51" -> -1|>,
              <|"63" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "62" -> 1|>,
              <|"12" -> 1, "61" -> -1|>,
              <|"21" -> 1, "62" -> -1|>,
              <|"22" -> 1, "61" -> 1|>,
              <|"31" -> 1|>,
              <|"32" -> 1|>,
              <|"43" -> 1|>,
              <|"53" -> 1|>
            },
            "dim" -> 8,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {<|"11" -> 1, "21" -> -1, "62" -> -2|>, <|"12" -> 1, "22" -> -1, "61" -> 2|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 18,
        "id" -> "electrogyration",
        "kind" -> "axial",
        "multiplicities" -> <|"A1p" -> 1, "A2p" -> 3, "E1pp" -> 4, "E2p" -> 2, "E3pp" -> 1|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"11" -> 2, "22" -> 2, "66" -> 1|>,
              <|"12" -> 2, "21" -> 2, "66" -> -1|>,
              <|"13" -> 1, "23" -> 1|>,
              <|"31" -> 1, "32" -> 1|>,
              <|"33" -> 1|>,
              <|"44" -> 1, "55" -> 1|>
            },
            "dim" -> 6,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {<|"16" -> 1, "26" -> -1, "61" -> -1, "62" -> 1|>, <|"45" -> 1, "54" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> -1|>,
              <|"12" -> 1, "21" -> -1|>,
              <|"13" -> 1, "23" -> -1|>,
              <|"16" -> 1, "26" -> 1|>,
              <|"31" -> 1, "32" -> -1|>,
              <|"36" -> 1|>,
              <|"44" -> 1, "55" -> -1|>,
              <|"45" -> 1, "54" -> 1|>,
              <|"61" -> 1, "62" -> 1|>,
              <|"63" -> 1|>
            },
            "dim" -> 10,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "12" -> -1, "21" -> -1, "22" -> 1, "66" -> -1|>,
              <|"16" -> 1, "26" -> -1, "61" -> 1, "62" -> -1|>
            },
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E4p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "65" -> -1|>,
              <|"15" -> 2, "64" -> 1|>,
              <|"24" -> 2, "65" -> 1|>,
              <|"25" -> 2, "64" -> -1|>,
              <|"34" -> 1|>,
              <|"35" -> 1|>,
              <|"41" -> 2, "56" -> -1|>,
              <|"42" -> 2, "56" -> 1|>,
              <|"43" -> 1|>,
              <|"46" -> 1, "52" -> -2|>,
              <|"51" -> 1, "52" -> 1|>,
              <|"53" -> 1|>
            },
            "dim" -> 12,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {
              <|"14" -> 1, "24" -> -1, "65" -> 1|>,
              <|"15" -> 1, "25" -> -1, "64" -> -1|>,
              <|"41" -> 1, "42" -> -1, "56" -> 1|>,
              <|"46" -> 1, "51" -> -1, "52" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 2
          |>
        },
        "dim" -> 36,
        "id" -> "photoelastic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 6, "A2p" -> 2, "E1pp" -> 6, "E2p" -> 5, "E3pp" -> 2, "E4p" -> 1|>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"1111" -> 3, "1122" -> 1, "2112" -> 1, "2222" -> 3|>,
              <|"1133" -> 1, "2233" -> 1|>,
              <|"3113" -> 1, "3223" -> 1|>,
              <|"3333" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "A1p",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"1112" -> 1, "1222" -> 3, "2111" -> -3, "2122" -> -1|>,
              <|"1233" -> 1, "2133" -> -1|>
            },
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2p",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"1111" -> 1, "2222" -> -1|>,
              <|"1112" -> 1, "2122" -> 1|>,
              <|"1122" -> 1, "2112" -> -1|>,
              <|"1133" -> 1, "2233" -> -1|>,
              <|"1222" -> 1, "2111" -> 1|>,
              <|"1233" -> 1, "2133" -> 1|>,
              <|"3113" -> 1, "3223" -> -1|>,
              <|"3123" -> 1|>
            },
            "dim" -> 8,
            "field" -> "Q",
            "irrep" -> "E2p",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"1111" -> 1, "1122" -> -1, "2112" -> -1, "2222" -> 1|>,
              <|"1112" -> 1, "1222" -> -1, "2111" -> 1, "2122" -> -1|>
            },
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E4p",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"1113" -> 2, "2123" -> 1|>,
              <|"1123" -> 1, "2223" -> 2|>,
              <|"1223" -> 2, "2123" -> -1|>,
              <|"1333" -> 1|>,
              <|"2113" -> 1, "2223" -> 1|>,
              <|"2333" -> 1|>,
              <|"3111" -> 3, "3122" -> 1|>,
              <|"3112" -> 1, "3222" -> 3|>,
              <|"3133" -> 1|>,
              <|"3233" -> 1|>
            },
            "dim" -> 10,
            "field" -> "Q",
            "irrep" -> "E1pp",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"1113" -> 1, "1223" -> -1, "2123" -> -1|>,
              <|"1123" -> 1, "2113" -> 1, "2223" -> -1|>,
              <|"3111" -> 1, "3122" -> -1|>,
              <|"3112" -> 1, "3222" -> -1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "E3pp",
            "multiplicity" -> 2
          |>
        },
        "dim" -> 30,
        "id" -> "third-harmonic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 4, "A2p" -> 2, "E1pp" -> 5, "E2p" -> 4, "E3pp" -> 2, "E4p" -> 1|>,
        "rank" -> 4
      |>,
      <|
        "dim" -> 81,
        "id" -> "general-4",
        "kind" -> "polar",
        "multiplicities" -> <|"A1p" -> 10, "A2p" -> 9, "E1pp" -> 16, "E2p" -> 10, "E3pp" -> 4, "E4p" -> 1|>,
        "rank" -> 4
      |>
    }
  |>,
  "character_table" -> <|
    "class_count" -> 12,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "angle" -> {0, 1},
        "axis_order_n" -> 1,
        "axis_type" -> "identity",
        "centralizer_order" -> 36,
        "det" -> 1,
        "display" -> "E",
        "element_order" -> 1,
        "id" -> "E",
        "inverse_class" -> "E",
        "label" -> "E",
        "pole" -> <|"kind" -> "none"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "E"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 9},
        "axis_order_n" -> 9,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> 1,
        "display" -> "2C_{9}",
        "element_order" -> 9,
        "id" -> "C9",
        "inverse_class" -> "C9",
        "label" -> "2C_9",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "C3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {2, 9},
        "axis_order_n" -> 9,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> 1,
        "display" -> "2C_{9}^{2}",
        "element_order" -> 9,
        "id" -> "C92",
        "inverse_class" -> "C92",
        "label" -> "2C_9^2",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "C3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 3},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> 1,
        "display" -> "2C_{3}",
        "element_order" -> 3,
        "id" -> "C3",
        "inverse_class" -> "C3",
        "label" -> "2C_3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "E"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {4, 9},
        "axis_order_n" -> 9,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> 1,
        "display" -> "2C_{9}^{4}",
        "element_order" -> 9,
        "id" -> "C94",
        "inverse_class" -> "C94",
        "label" -> "2C_9^4",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C9",
        "power_maps" -> <|"2" -> "C9", "3" -> "C3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 2},
        "axis_order_n" -> 2,
        "axis_type" -> "perpendicular",
        "centralizer_order" -> 4,
        "det" -> 1,
        "display" -> "9C_{2}",
        "element_order" -> 2,
        "id" -> "C2",
        "inverse_class" -> "C2",
        "label" -> "9C_2",
        "pole" -> <|"azimuth_turn" -> {0, 1}, "kind" -> "axis"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "C2"|>,
        "size" -> 9
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {0, 1},
        "axis_order_n" -> 2,
        "axis_type" -> "horizontal-mirror",
        "centralizer_order" -> 36,
        "det" -> -1,
        "display" -> "\\sigma_{h}",
        "element_order" -> 2,
        "id" -> "sh",
        "inverse_class" -> "sh",
        "label" -> "sigma_h",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "sh"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 9},
        "axis_order_n" -> 18,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> -1,
        "display" -> "2S_{9}",
        "element_order" -> 18,
        "id" -> "S9",
        "inverse_class" -> "S9",
        "label" -> "2S_9",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "S3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {7, 9},
        "axis_order_n" -> 18,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> -1,
        "display" -> "2S_{9}^{7}",
        "element_order" -> 18,
        "id" -> "S97",
        "inverse_class" -> "S97",
        "label" -> "2S_9^7",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "S3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 3},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> -1,
        "display" -> "2S_{3}",
        "element_order" -> 6,
        "id" -> "S3",
        "inverse_class" -> "S3",
        "label" -> "2S_3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "sh"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {5, 9},
        "axis_order_n" -> 18,
        "axis_type" -> "principal",
        "centralizer_order" -> 18,
        "det" -> -1,
        "display" -> "2S_{9}^{5}",
        "element_order" -> 18,
        "id" -> "S95",
        "inverse_class" -> "S95",
        "label" -> "2S_9^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C9",
        "power_maps" -> <|"2" -> "C9", "3" -> "S3"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {0, 1},
        "axis_order_n" -> 2,
        "axis_type" -> "vertical-mirror",
        "centralizer_order" -> 4,
        "det" -> -1,
        "display" -> "9\\sigma_{v}",
        "element_order" -> 2,
        "id" -> "sv",
        "inverse_class" -> "sv",
        "label" -> "9sigma_v",
        "pole" -> <|"azimuth_turn" -> {0, 1}, "kind" -> "plane_normal_in_xy"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "sv"|>,
        "size" -> 9
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{1}'",
        "frobenius_schur" -> 1,
        "id" -> "A1p",
        "image" -> "C_1",
        "kernel" -> "n14",
        "label" -> "A_1'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_1'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, -1, 1, 1, 1, 1, 1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{2}'",
        "frobenius_schur" -> 1,
        "id" -> "A2p",
        "image" -> "C_2",
        "kernel" -> "n12",
        "label" -> "A_2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_2'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          0,
          2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1}'",
        "frobenius_schur" -> 1,
        "id" -> "E1p",
        "image" -> "C_9v",
        "kernel" -> "n02",
        "label" -> "E_1'",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 1,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 0
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          0,
          2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{2}'",
        "frobenius_schur" -> 1,
        "id" -> "E2p",
        "image" -> "C_9v",
        "kernel" -> "n02",
        "label" -> "E_2'",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 2,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 0
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_2'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {2, -1, -1, 2, -1, 0, 2, -1, -1, 2, -1, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3}'",
        "frobenius_schur" -> 1,
        "id" -> "E3p",
        "image" -> "C_3v",
        "kernel" -> "n07",
        "label" -> "E_3'",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 3,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 0
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          0,
          2,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{4}'",
        "frobenius_schur" -> 1,
        "id" -> "E4p",
        "image" -> "C_9v",
        "kernel" -> "n02",
        "label" -> "E_4'",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 4,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 0
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_4'",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{1}''",
        "frobenius_schur" -> 1,
        "id" -> "A1pp",
        "image" -> "C_2",
        "kernel" -> "n11",
        "label" -> "A_1''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_1''",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{2}''",
        "frobenius_schur" -> 1,
        "id" -> "A2pp",
        "image" -> "C_2",
        "kernel" -> "n13",
        "label" -> "A_2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_2''",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          0,
          -2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          1,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1}''",
        "frobenius_schur" -> 1,
        "id" -> "E1pp",
        "image" -> "C_18v",
        "kernel" -> "n00",
        "label" -> "E_1''",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{-1, 0}, {0, -1}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 1,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 1
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1''",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          0,
          -2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{2}''",
        "frobenius_schur" -> 1,
        "id" -> "E2pp",
        "image" -> "C_18v",
        "kernel" -> "n00",
        "label" -> "E_2''",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{-1, 0}, {0, -1}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 2,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 1
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_2''",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {2, -1, -1, 2, -1, 0, -2, 1, 1, -2, 1, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3}''",
        "frobenius_schur" -> 1,
        "id" -> "E3pp",
        "image" -> "C_6v",
        "kernel" -> "n04",
        "label" -> "E_3''",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{-1, 0}, {0, -1}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1, 0}, {0, -1}},
            {{-1, 0}, {0, -1}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 3,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 1
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3''",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          0,
          -2,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{4}''",
        "frobenius_schur" -> 1,
        "id" -> "E4pp",
        "image" -> "C_18v",
        "kernel" -> "n00",
        "label" -> "E_4''",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}}
          },
          "construction" -> <|
            "basis" -> "{(x-iy)^k z^a, (x+iy)^k z^a}",
            "harmonic_k" -> 4,
            "method" -> "axial-monomial",
            "note" -> "D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33",
            "z_parity_exponent" -> 1
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_4''",
        "pair_label" -> Null
      |>
    }
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {"A1p", "A2p", "E1p", "E2p", "E3p", "E4p", "A1pp", "A2pp", "E1pp", "E2pp", "E3pp", "E4pp"},
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1p",
        "b" -> "A1p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A2p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E1p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E2p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E3p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "A2p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E1p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E2p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E3p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E1p",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E2p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E2p",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E3p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E3p",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E4p",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2pp",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "A1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "A2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E1pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E2pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E3pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E4pp",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> 1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A2p",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>
    }
  |>,
  "elements" -> <|
    "count" -> 36,
    "identity_index" -> 0,
    "items" -> {
      <|
        "angle" -> {0, 1},
        "class_id" -> "E",
        "class_label" -> "E",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {0, 1}|>
        |>,
        "index" -> 0,
        "inverse" -> 0,
        "matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 0,
          "axis_index" -> Null,
          "name" -> "E",
          "root" -> "E",
          "sense" -> Null
        |>,
        "order" -> 1,
        "pole" -> <|"kind" -> "none"|>,
        "symbol" -> "E"
      |>,
      <|
        "angle" -> {1, 9},
        "class_id" -> "C9",
        "class_label" -> "2C_9",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 9}|>
        |>,
        "index" -> 1,
        "inverse" -> 2,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^+",
          "root" -> "C_9",
          "sense" -> "+"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9"
      |>,
      <|
        "angle" -> {8, 9},
        "class_id" -> "C9",
        "class_label" -> "2C_9",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 9}|>
        |>,
        "index" -> 2,
        "inverse" -> 1,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^-",
          "root" -> "C_9",
          "sense" -> "-"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9^8"
      |>,
      <|
        "angle" -> {2, 9},
        "class_id" -> "C92",
        "class_label" -> "2C_9^2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {2, 9}|>
        |>,
        "index" -> 3,
        "inverse" -> 4,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^2+",
          "root" -> "C_9^2",
          "sense" -> "+"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9^2"
      |>,
      <|
        "angle" -> {7, 9},
        "class_id" -> "C92",
        "class_label" -> "2C_9^2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-2, 9}|>
        |>,
        "index" -> 4,
        "inverse" -> 3,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^2-",
          "root" -> "C_9^2",
          "sense" -> "-"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9^7"
      |>,
      <|
        "angle" -> {1, 3},
        "class_id" -> "C3",
        "class_label" -> "2C_3",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 5,
        "inverse" -> 6,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_3^+",
          "root" -> "C_3",
          "sense" -> "+"
        |>,
        "order" -> 3,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_3"
      |>,
      <|
        "angle" -> {2, 3},
        "class_id" -> "C3",
        "class_label" -> "2C_3",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 6,
        "inverse" -> 5,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_3^-",
          "root" -> "C_3",
          "sense" -> "-"
        |>,
        "order" -> 3,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_3^2"
      |>,
      <|
        "angle" -> {4, 9},
        "class_id" -> "C94",
        "class_label" -> "2C_9^4",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {4, 9}|>
        |>,
        "index" -> 7,
        "inverse" -> 8,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^4+",
          "root" -> "C_9^4",
          "sense" -> "+"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9^4"
      |>,
      <|
        "angle" -> {5, 9},
        "class_id" -> "C94",
        "class_label" -> "2C_9^4",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-4, 9}|>
        |>,
        "index" -> 8,
        "inverse" -> 7,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_9^4-",
          "root" -> "C_9^4",
          "sense" -> "-"
        |>,
        "order" -> 9,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_9^5"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 2}|>
        |>,
        "index" -> 9,
        "inverse" -> 9,
        "matrix" -> {{1, 0, 0}, {0, -1, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 1,
          "name" -> "C_2(1)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-7, 18}|>
        |>,
        "index" -> 10,
        "inverse" -> 10,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 2,
          "name" -> "C_2(2)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-5, 18}|>
        |>,
        "index" -> 11,
        "inverse" -> 11,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 3,
          "name" -> "C_2(3)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 12,
        "inverse" -> 12,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 4,
          "name" -> "C_2(4)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 18}|>
        |>,
        "index" -> 13,
        "inverse" -> 13,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 5,
          "name" -> "C_2(5)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 18}|>
        |>,
        "index" -> 14,
        "inverse" -> 14,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 6,
          "name" -> "C_2(6)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 15,
        "inverse" -> 15,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 7,
          "name" -> "C_2(7)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {5, 18}|>
        |>,
        "index" -> 16,
        "inverse" -> 16,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 8,
          "name" -> "C_2(8)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {7, 18}|>
        |>,
        "index" -> 17,
        "inverse" -> 17,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 9,
          "name" -> "C_2(9)",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sh",
        "class_label" -> "sigma_h",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 2}|>
        |>,
        "index" -> 18,
        "inverse" -> 18,
        "matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "sigma_h",
          "root" -> "sigma_h",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
        "symbol" -> "sigma_h"
      |>,
      <|
        "angle" -> {1, 9},
        "class_id" -> "S9",
        "class_label" -> "2S_9",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-7, 18}|>
        |>,
        "index" -> 19,
        "inverse" -> 20,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^+",
          "root" -> "S_9",
          "sense" -> "+"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9"
      |>,
      <|
        "angle" -> {8, 9},
        "class_id" -> "S9",
        "class_label" -> "2S_9",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {7, 18}|>
        |>,
        "index" -> 20,
        "inverse" -> 19,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^-",
          "root" -> "S_9",
          "sense" -> "-"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9^17"
      |>,
      <|
        "angle" -> {2, 9},
        "class_id" -> "S97",
        "class_label" -> "2S_9^7",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-5, 18}|>
        |>,
        "index" -> 21,
        "inverse" -> 22,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^7+",
          "root" -> "S_9^7",
          "sense" -> "+"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9^11"
      |>,
      <|
        "angle" -> {7, 9},
        "class_id" -> "S97",
        "class_label" -> "2S_9^7",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {5, 18}|>
        |>,
        "index" -> 22,
        "inverse" -> 21,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^7-",
          "root" -> "S_9^7",
          "sense" -> "-"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9^7"
      |>,
      <|
        "angle" -> {1, 3},
        "class_id" -> "S3",
        "class_label" -> "2S_3",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 23,
        "inverse" -> 24,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_3^+",
          "root" -> "S_3",
          "sense" -> "+"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_3"
      |>,
      <|
        "angle" -> {2, 3},
        "class_id" -> "S3",
        "class_label" -> "2S_3",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 24,
        "inverse" -> 23,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_3^-",
          "root" -> "S_3",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_3^5"
      |>,
      <|
        "angle" -> {4, 9},
        "class_id" -> "S95",
        "class_label" -> "2S_9^5",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 18}|>
        |>,
        "index" -> 25,
        "inverse" -> 26,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^5+",
          "root" -> "S_9^5",
          "sense" -> "+"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9^13"
      |>,
      <|
        "angle" -> {5, 9},
        "class_id" -> "S95",
        "class_label" -> "2S_9^5",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 18}|>
        |>,
        "index" -> 26,
        "inverse" -> 25,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_9^5-",
          "root" -> "S_9^5",
          "sense" -> "-"
        |>,
        "order" -> 18,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_9^5"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {0, 1}|>
        |>,
        "index" -> 27,
        "inverse" -> 27,
        "matrix" -> {{1, 0, 0}, {0, -1, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 1,
          "name" -> "sigma_v(1)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 9}|>
        |>,
        "index" -> 28,
        "inverse" -> 28,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 2,
          "name" -> "sigma_v(2)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {2, 9}|>
        |>,
        "index" -> 29,
        "inverse" -> 29,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 3,
          "name" -> "sigma_v(3)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 30,
        "inverse" -> 30,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 4,
          "name" -> "sigma_v(4)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {4, 9}|>
        |>,
        "index" -> 31,
        "inverse" -> 31,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 5,
          "name" -> "sigma_v(5)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-4, 9}|>
        |>,
        "index" -> 32,
        "inverse" -> 32,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 6,
          "name" -> "sigma_v(6)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 33,
        "inverse" -> 33,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 7,
          "name" -> "sigma_v(7)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-2, 9}|>
        |>,
        "index" -> 34,
        "inverse" -> 34,
        "matrix" -> {
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 8,
          "name" -> "sigma_v(8)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "9sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 9}|>
        |>,
        "index" -> 35,
        "inverse" -> 35,
        "matrix" -> {
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 9,
          "axis_index" -> 9,
          "name" -> "sigma_v(9)",
          "root" -> "sigma_v",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            0
          },
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_v"
      |>
    },
    "multiplication_table" -> {
      {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
      {1, 3, 0, 5, 2, 7, 4, 8, 6, 17, 9, 10, 11, 12, 13, 14, 15, 16, 19, 21, 18, 23, 20, 25, 22, 26, 24, 35, 27, 28, 29, 30, 31, 32, 33, 34},
      {2, 0, 4, 1, 6, 3, 8, 5, 7, 10, 11, 12, 13, 14, 15, 16, 17, 9, 20, 18, 22, 19, 24, 21, 26, 23, 25, 28, 29, 30, 31, 32, 33, 34, 35, 27},
      {3, 5, 1, 7, 0, 8, 2, 6, 4, 16, 17, 9, 10, 11, 12, 13, 14, 15, 21, 23, 19, 25, 18, 26, 20, 24, 22, 34, 35, 27, 28, 29, 30, 31, 32, 33},
      {4, 2, 6, 0, 8, 1, 7, 3, 5, 11, 12, 13, 14, 15, 16, 17, 9, 10, 22, 20, 24, 18, 26, 19, 25, 21, 23, 29, 30, 31, 32, 33, 34, 35, 27, 28},
      {5, 7, 3, 8, 1, 6, 0, 4, 2, 15, 16, 17, 9, 10, 11, 12, 13, 14, 23, 25, 21, 26, 19, 24, 18, 22, 20, 33, 34, 35, 27, 28, 29, 30, 31, 32},
      {6, 4, 8, 2, 7, 0, 5, 1, 3, 12, 13, 14, 15, 16, 17, 9, 10, 11, 24, 22, 26, 20, 25, 18, 23, 19, 21, 30, 31, 32, 33, 34, 35, 27, 28, 29},
      {7, 8, 5, 6, 3, 4, 1, 2, 0, 14, 15, 16, 17, 9, 10, 11, 12, 13, 25, 26, 23, 24, 21, 22, 19, 20, 18, 32, 33, 34, 35, 27, 28, 29, 30, 31},
      {8, 6, 7, 4, 5, 2, 3, 0, 1, 13, 14, 15, 16, 17, 9, 10, 11, 12, 26, 24, 25, 22, 23, 20, 21, 18, 19, 31, 32, 33, 34, 35, 27, 28, 29, 30},
      {9, 10, 17, 11, 16, 12, 15, 13, 14, 0, 1, 3, 5, 7, 8, 6, 4, 2, 27, 28, 35, 29, 34, 30, 33, 31, 32, 18, 19, 21, 23, 25, 26, 24, 22, 20},
      {10, 11, 9, 12, 17, 13, 16, 14, 15, 2, 0, 1, 3, 5, 7, 8, 6, 4, 28, 29, 27, 30, 35, 31, 34, 32, 33, 20, 18, 19, 21, 23, 25, 26, 24, 22},
      {11, 12, 10, 13, 9, 14, 17, 15, 16, 4, 2, 0, 1, 3, 5, 7, 8, 6, 29, 30, 28, 31, 27, 32, 35, 33, 34, 22, 20, 18, 19, 21, 23, 25, 26, 24},
      {12, 13, 11, 14, 10, 15, 9, 16, 17, 6, 4, 2, 0, 1, 3, 5, 7, 8, 30, 31, 29, 32, 28, 33, 27, 34, 35, 24, 22, 20, 18, 19, 21, 23, 25, 26},
      {13, 14, 12, 15, 11, 16, 10, 17, 9, 8, 6, 4, 2, 0, 1, 3, 5, 7, 31, 32, 30, 33, 29, 34, 28, 35, 27, 26, 24, 22, 20, 18, 19, 21, 23, 25},
      {14, 15, 13, 16, 12, 17, 11, 9, 10, 7, 8, 6, 4, 2, 0, 1, 3, 5, 32, 33, 31, 34, 30, 35, 29, 27, 28, 25, 26, 24, 22, 20, 18, 19, 21, 23},
      {15, 16, 14, 17, 13, 9, 12, 10, 11, 5, 7, 8, 6, 4, 2, 0, 1, 3, 33, 34, 32, 35, 31, 27, 30, 28, 29, 23, 25, 26, 24, 22, 20, 18, 19, 21},
      {16, 17, 15, 9, 14, 10, 13, 11, 12, 3, 5, 7, 8, 6, 4, 2, 0, 1, 34, 35, 33, 27, 32, 28, 31, 29, 30, 21, 23, 25, 26, 24, 22, 20, 18, 19},
      {17, 9, 16, 10, 15, 11, 14, 12, 13, 1, 3, 5, 7, 8, 6, 4, 2, 0, 35, 27, 34, 28, 33, 29, 32, 30, 31, 19, 21, 23, 25, 26, 24, 22, 20, 18},
      {18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
      {19, 21, 18, 23, 20, 25, 22, 26, 24, 35, 27, 28, 29, 30, 31, 32, 33, 34, 1, 3, 0, 5, 2, 7, 4, 8, 6, 17, 9, 10, 11, 12, 13, 14, 15, 16},
      {20, 18, 22, 19, 24, 21, 26, 23, 25, 28, 29, 30, 31, 32, 33, 34, 35, 27, 2, 0, 4, 1, 6, 3, 8, 5, 7, 10, 11, 12, 13, 14, 15, 16, 17, 9},
      {21, 23, 19, 25, 18, 26, 20, 24, 22, 34, 35, 27, 28, 29, 30, 31, 32, 33, 3, 5, 1, 7, 0, 8, 2, 6, 4, 16, 17, 9, 10, 11, 12, 13, 14, 15},
      {22, 20, 24, 18, 26, 19, 25, 21, 23, 29, 30, 31, 32, 33, 34, 35, 27, 28, 4, 2, 6, 0, 8, 1, 7, 3, 5, 11, 12, 13, 14, 15, 16, 17, 9, 10},
      {23, 25, 21, 26, 19, 24, 18, 22, 20, 33, 34, 35, 27, 28, 29, 30, 31, 32, 5, 7, 3, 8, 1, 6, 0, 4, 2, 15, 16, 17, 9, 10, 11, 12, 13, 14},
      {24, 22, 26, 20, 25, 18, 23, 19, 21, 30, 31, 32, 33, 34, 35, 27, 28, 29, 6, 4, 8, 2, 7, 0, 5, 1, 3, 12, 13, 14, 15, 16, 17, 9, 10, 11},
      {25, 26, 23, 24, 21, 22, 19, 20, 18, 32, 33, 34, 35, 27, 28, 29, 30, 31, 7, 8, 5, 6, 3, 4, 1, 2, 0, 14, 15, 16, 17, 9, 10, 11, 12, 13},
      {26, 24, 25, 22, 23, 20, 21, 18, 19, 31, 32, 33, 34, 35, 27, 28, 29, 30, 8, 6, 7, 4, 5, 2, 3, 0, 1, 13, 14, 15, 16, 17, 9, 10, 11, 12},
      {27, 28, 35, 29, 34, 30, 33, 31, 32, 18, 19, 21, 23, 25, 26, 24, 22, 20, 9, 10, 17, 11, 16, 12, 15, 13, 14, 0, 1, 3, 5, 7, 8, 6, 4, 2},
      {28, 29, 27, 30, 35, 31, 34, 32, 33, 20, 18, 19, 21, 23, 25, 26, 24, 22, 10, 11, 9, 12, 17, 13, 16, 14, 15, 2, 0, 1, 3, 5, 7, 8, 6, 4},
      {29, 30, 28, 31, 27, 32, 35, 33, 34, 22, 20, 18, 19, 21, 23, 25, 26, 24, 11, 12, 10, 13, 9, 14, 17, 15, 16, 4, 2, 0, 1, 3, 5, 7, 8, 6},
      {30, 31, 29, 32, 28, 33, 27, 34, 35, 24, 22, 20, 18, 19, 21, 23, 25, 26, 12, 13, 11, 14, 10, 15, 9, 16, 17, 6, 4, 2, 0, 1, 3, 5, 7, 8},
      {31, 32, 30, 33, 29, 34, 28, 35, 27, 26, 24, 22, 20, 18, 19, 21, 23, 25, 13, 14, 12, 15, 11, 16, 10, 17, 9, 8, 6, 4, 2, 0, 1, 3, 5, 7},
      {32, 33, 31, 34, 30, 35, 29, 27, 28, 25, 26, 24, 22, 20, 18, 19, 21, 23, 14, 15, 13, 16, 12, 17, 11, 9, 10, 7, 8, 6, 4, 2, 0, 1, 3, 5},
      {33, 34, 32, 35, 31, 27, 30, 28, 29, 23, 25, 26, 24, 22, 20, 18, 19, 21, 15, 16, 14, 17, 13, 9, 12, 10, 11, 5, 7, 8, 6, 4, 2, 0, 1, 3},
      {34, 35, 33, 27, 32, 28, 31, 29, 30, 21, 23, 25, 26, 24, 22, 20, 18, 19, 16, 17, 15, 9, 14, 10, 13, 11, 12, 3, 5, 7, 8, 6, 4, 2, 0, 1},
      {35, 27, 34, 28, 33, 29, 32, 30, 31, 19, 21, 23, 25, 26, 24, 22, 20, 18, 17, 9, 16, 10, 15, 11, 14, 12, 13, 1, 3, 5, 7, 8, 6, 4, 2, 0}
    }
  |>,
  "fundamental_domain" -> <|
    "cell" -> <|
      "facets" -> {
        <|
          "angle" -> {1, 9},
          "distance" -> (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          "element" -> 1,
          "inverse" -> 2,
          "unit_axis" -> {0, 0, 1}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 9,
          "inverse" -> 9,
          "unit_axis" -> {1, 0, 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 10,
          "inverse" -> 10,
          "unit_axis" -> {
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          }
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 11,
          "inverse" -> 11,
          "unit_axis" -> {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          }
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 12,
          "inverse" -> 12,
          "unit_axis" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 13,
          "inverse" -> 13,
          "unit_axis" -> {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          }
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 14,
          "inverse" -> 14,
          "unit_axis" -> {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          }
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 15,
          "inverse" -> 15,
          "unit_axis" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 16,
          "inverse" -> 16,
          "unit_axis" -> {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          }
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 17,
          "inverse" -> 17,
          "unit_axis" -> {
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          }
        |>
      },
      "shape" -> "prism",
      "vertices" -> {
        {
          0,
          (4/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 4/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -1/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -1/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          1,
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          -1,
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          1,
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          -1,
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 1/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 1/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          0,
          (-4/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -4/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36])
        },
        {
          0,
          (4/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 4/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -1/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -1/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          1,
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          -1,
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 4/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + -2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          1,
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          -1,
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 1/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-2/3 Exp[2 Pi I/36] + 2/3 Exp[2 Pi I 3/36] + -2/3 Exp[2 Pi I 5/36] + 1/3 Exp[2 Pi I 7/36] + -1/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (1 + Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 + -1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (-1/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + -1/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + -1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (1/3 Exp[2 Pi I/36] + -4/3 Exp[2 Pi I 3/36] + 1/3 Exp[2 Pi I 5/36] + -2/3 Exp[2 Pi I 7/36] + 2/3 Exp[2 Pi I 9/36] + 1/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        },
        {
          0,
          (-4/3 Exp[2 Pi I/36] + 4/3 Exp[2 Pi I 3/36] + -4/3 Exp[2 Pi I 5/36] + 2/3 Exp[2 Pi I 7/36] + -2/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36]),
          (2/3 Exp[2 Pi I/36] + -2/3 Exp[2 Pi I 3/36] + 2/3 Exp[2 Pi I 5/36] + -4/3 Exp[2 Pi I 7/36] + 1/3 Exp[2 Pi I 9/36] + 2/3 Exp[2 Pi I 11/36])
        }
      }
    |>,
    "components" -> {"proper"},
    "harmonics" -> <|
      "blocks" -> "rotation/D9h#/subduction_basis",
      "count" -> {
        <|"J" -> 0, "harmonics" -> 1, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 0, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 1, "harmonics" -> 0, "invariants" -> 0, "p" -> 1|>,
        <|"J" -> 1, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 2, "harmonics" -> 5, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 2, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 3, "harmonics" -> 0, "invariants" -> 0, "p" -> 1|>,
        <|"J" -> 3, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 4, "harmonics" -> 9, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 4, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 5, "harmonics" -> 0, "invariants" -> 0, "p" -> 1|>,
        <|"J" -> 5, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 6, "harmonics" -> 13, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 6, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 7, "harmonics" -> 0, "invariants" -> 0, "p" -> 1|>,
        <|"J" -> 7, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 8, "harmonics" -> 17, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 8, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 9, "harmonics" -> 0, "invariants" -> 0, "p" -> 1|>,
        <|"J" -> 9, "harmonics" -> 19, "invariants" -> 1, "p" -> -1|>,
        <|"J" -> 10, "harmonics" -> 21, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 10, "harmonics" -> 21, "invariants" -> 1, "p" -> -1|>
      },
      "determinant" -> "A1pp",
      "euler" -> "rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler",
      "generating_function" -> <|
        "denominator" -> {2, 2, 9, 9},
        "numerators" -> {
          <|
            "coefficients" -> {1, 0, 3, 0, 0, 0, 0, 0, 0, 17, 0, -21},
            "irrep_id" -> "A1p",
            "parity" -> "(-1)^J"
          |>,
          <|
            "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 21, 0, -17, 0, 0, 0, 0, 0, 0, -3, 0, -1},
            "irrep_id" -> "A1pp",
            "parity" -> "-(-1)^J"
          |>
        }
      |>,
      "norm" -> <|
        "divisor" -> <|"coefficient" -> 2, "constant" -> 1, "index_symbol" -> "J"|>,
        "rule" -> "the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)",
        "volume" -> "rotation/D9h#/fundamental_domain/volumes/domain"
      |>,
      "rule" -> "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
      "trivial" -> "A1p"
    |>,
    "space" -> <|
      "lens" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
      "name" -> "prism space"
    |>,
    "volumes" -> <|
      "cell" -> <|"coefficient" -> {4, 9}, "dimension" -> 3, "pi_power" -> 2|>,
      "domain" -> <|"coefficient" -> {4, 9}, "dimension" -> 3, "pi_power" -> 2|>,
      "group" -> <|"coefficient" -> {36, 1}, "dimension" -> 0, "pi_power" -> 0|>,
      "o3" -> <|"coefficient" -> {16, 1}, "dimension" -> 3, "pi_power" -> 2|>
    |>
  |>,
  "fusion" -> <|
    "identity" -> "A1p",
    "irreps" -> {"A1p", "A2p", "E1p", "E2p", "E3p", "E4p", "A1pp", "A2pp", "E1pp", "E2pp", "E3pp", "E4pp"},
    "kind" -> "table",
    "n_irreps" -> 12,
    "products" -> {
      <|
        "a" -> "A1p",
        "antisymmetric" -> {},
        "b" -> "A1p",
        "diagonal" -> True,
        "display" -> "A_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A2p",
        "diagonal" -> False,
        "display" -> "A_2'",
        "terms" -> {<|"irrep" -> "A2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E1p",
        "diagonal" -> False,
        "display" -> "E_1'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E2p",
        "diagonal" -> False,
        "display" -> "E_2'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E3p",
        "diagonal" -> False,
        "display" -> "E_3'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E4p",
        "diagonal" -> False,
        "display" -> "E_4'",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "A_1''",
        "terms" -> {<|"irrep" -> "A1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "A_2''",
        "terms" -> {<|"irrep" -> "A2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_1''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_2''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_3''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_4''",
        "terms" -> {<|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "antisymmetric" -> {},
        "b" -> "A2p",
        "diagonal" -> True,
        "display" -> "A_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E1p",
        "diagonal" -> False,
        "display" -> "E_1'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E2p",
        "diagonal" -> False,
        "display" -> "E_2'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E3p",
        "diagonal" -> False,
        "display" -> "E_3'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E4p",
        "diagonal" -> False,
        "display" -> "E_4'",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "A_2''",
        "terms" -> {<|"irrep" -> "A2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "A_1''",
        "terms" -> {<|"irrep" -> "A1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_1''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_2''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_3''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_4''",
        "terms" -> {<|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E1p",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_2'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E2p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E2p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E2p",
        "diagonal" -> False,
        "display" -> "E_1' + E_3'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3p",
        "diagonal" -> False,
        "display" -> "E_2' + E_4'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E4p",
        "diagonal" -> False,
        "display" -> "E_3' + E_4'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "E_1''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "E_1''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "A_1'' + A_2'' + E_2''",
        "terms" -> {
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>,
          <|"irrep" -> "E2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_3''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_2'' + E_4''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_3'' + E_4''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E2p",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_4'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E4p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E3p",
        "diagonal" -> False,
        "display" -> "E_1' + E_4'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E4p",
        "diagonal" -> False,
        "display" -> "E_2' + E_3'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "E_2''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "E_2''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_3''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "A_1'' + A_2'' + E_4''",
        "terms" -> {
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>,
          <|"irrep" -> "E4pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_4''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_2'' + E_3''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E3p",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_3'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E3p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E4p",
        "diagonal" -> False,
        "display" -> "E_1' + E_2'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "E_3''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "E_3''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_2'' + E_4''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_4''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "A_1'' + A_2'' + E_3''",
        "terms" -> {
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>,
          <|"irrep" -> "E3pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_2''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E4p",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E1p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E1p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "A1pp",
        "diagonal" -> False,
        "display" -> "E_4''",
        "terms" -> {<|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "E_4''",
        "terms" -> {<|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_3'' + E_4''",
        "terms" -> {<|"irrep" -> "E3pp", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_2'' + E_3''",
        "terms" -> {<|"irrep" -> "E2pp", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_1'' + E_2''",
        "terms" -> {<|"irrep" -> "E1pp", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "A_1'' + A_2'' + E_1''",
        "terms" -> {
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>,
          <|"irrep" -> "E1pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "A1pp",
        "antisymmetric" -> {},
        "b" -> "A1pp",
        "diagonal" -> True,
        "display" -> "A_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "A2pp",
        "diagonal" -> False,
        "display" -> "A_2'",
        "terms" -> {<|"irrep" -> "A2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_1'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_2'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_3'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_4'",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "antisymmetric" -> {},
        "b" -> "A2pp",
        "diagonal" -> True,
        "display" -> "A_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E1pp",
        "diagonal" -> False,
        "display" -> "E_1'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_2'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_3'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_4'",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E1pp",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_2'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E2p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E2p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E2pp",
        "diagonal" -> False,
        "display" -> "E_1' + E_3'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_2' + E_4'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_3' + E_4'",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E2pp",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_4'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E4p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E3pp",
        "diagonal" -> False,
        "display" -> "E_1' + E_4'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_2' + E_3'",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E3pp",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_3'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E3p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E3p", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E4pp",
        "diagonal" -> False,
        "display" -> "E_1' + E_2'",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "antisymmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>},
        "b" -> "E4pp",
        "diagonal" -> True,
        "display" -> "A_1' + {A_2'} + E_1'",
        "symmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>, <|"irrep" -> "E1p", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E1p", "mult" -> 1|>
        }
      |>
    }
  |>,
  "group" -> <|
    "abstract_type" -> "Dih(36)",
    "allowed_properties" -> {
      <|
        "jahn" -> "e[V2]V",
        "properties" -> {"electrogyration"},
        "spaces" -> {"electrogyration"}
      |>,
      <|
        "jahn" -> "eV[V2]",
        "properties" -> {"the imaginary part of second-harmonic generation by a magnetic dipole"},
        "spaces" -> {"piezoelectric"}
      |>
    },
    "alternative_names" -> {},
    "altmann_T" -> 38,
    "automorphisms" -> <|
      "class_orbits" -> {{"E"}, {"C9", "C92", "C94"}, {"C3"}, {"C2", "sv"}, {"sh"}, {"S9", "S97", "S95"}, {"S3"}},
      "induced_class_orbits" -> {{"E"}, {"C9"}, {"C92"}, {"C3"}, {"C94"}, {"C2"}, {"sh"}, {"S9"}, {"S97"}, {"S3"}, {"S95"}, {"sv"}},
      "induced_irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p"},
        {"E2p"},
        {"E3p"},
        {"E4p"},
        {"A1pp"},
        {"A2pp"},
        {"E1pp"},
        {"E2pp"},
        {"E3pp"},
        {"E4pp"}
      },
      "induced_order" -> 18,
      "inner_order" -> 18,
      "irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p", "E2p", "E4p"},
        {"E3p"},
        {"A1pp", "A2pp"},
        {"E1pp", "E2pp", "E4pp"},
        {"E3pp"}
      },
      "order" -> 108,
      "outer_order" -> 6
    |>,
    "center" -> <|
      "index" -> 18,
      "node" -> "n02",
      "o3_class" -> "C1v",
      "order" -> 2,
      "schoenflies" -> "C_s"
    |>,
    "centralizer" -> <|"normalizer_index" -> 18, "schoenflies" -> "C_2h"|>,
    "commutator_subgroup" -> <|
      "index" -> 4,
      "node" -> "n09",
      "o3_class" -> "C9",
      "order" -> 9,
      "schoenflies" -> "C_9"
    |>,
    "contains_inversion" -> False,
    "contains_sigma_h" -> True,
    "conway_smith" -> "DD(18)",
    "crystal_family" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "crystal_system" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "crystallographic" -> False,
    "determinant_character" -> "A1pp",
    "family" -> <|"N" -> 9, "name" -> "Dnh"|>,
    "gap_smallgroup_id" -> {36, 4},
    "hermann_mauguin" -> "-18m2",
    "hk" -> <|"H" -> "D_18", "K" -> "D_9"|>,
    "ihrig_golubitsky" -> "D_18^d",
    "lattices" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "laue_class" -> <|"index" -> 2, "schoenflies" -> "D_18h"|>,
    "normalizer" -> <|"index" -> 2, "schoenflies" -> "D_18h"|>,
    "o3_conjugates" -> {},
    "olive" -> "D_18^h",
    "orbifold" -> "*229",
    "order" -> 36,
    "polar" -> False,
    "principal_axis" -> {0, 0, 1},
    "product_form" -> <|
      "count" -> <|"direct" -> 2, "semidirect" -> 5|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E"},
            "class_size" -> 1,
            "node" -> "n11",
            "o3_class" -> "D9",
            "order" -> 18,
            "schoenflies" -> "D_9"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n02",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_9 x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n13",
            "o3_class" -> "C9v",
            "order" -> 18,
            "schoenflies" -> "C_9v"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n02",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_9v x C_s"
        |>
      },
      "rotation_subgroup" -> <|
        "improper_complements" -> {
          <|"kind" -> "direct", "node" -> "n02", "o3_class" -> "C1v", "schoenflies" -> "C_s"|>,
          <|
            "kind" -> "semidirect",
            "node" -> "n03",
            "o3_class" -> "C1v",
            "schoenflies" -> "C_s"
          |>
        },
        "index" -> 2,
        "node" -> "n11",
        "o3_class" -> "D9",
        "schoenflies" -> "D_9"
      |>,
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E"},
            "class_size" -> 1,
            "node" -> "n11",
            "o3_class" -> "D9",
            "order" -> 18,
            "schoenflies" -> "D_9"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 9,
            "node" -> "n03",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_9 : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "S3", "S9", "S95", "S97", "sh"},
            "class_size" -> 1,
            "node" -> "n12",
            "o3_class" -> "C9h",
            "order" -> 18,
            "schoenflies" -> "C_9h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 9,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_9h : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "S3", "S9", "S95", "S97", "sh"},
            "class_size" -> 1,
            "node" -> "n12",
            "o3_class" -> "C9h",
            "order" -> 18,
            "schoenflies" -> "C_9h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 9,
            "node" -> "n03",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_9h : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n13",
            "o3_class" -> "C9v",
            "order" -> 18,
            "schoenflies" -> "C_9v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 9,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_9v : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E"},
            "class_size" -> 1,
            "node" -> "n09",
            "o3_class" -> "C9",
            "order" -> 9,
            "schoenflies" -> "C_9"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "sh", "sv"},
            "class_size" -> 9,
            "node" -> "n05",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_9 : C_2v"
        |>
      }
    |>,
    "rotation_subgroup" -> "D_9",
    "schoenflies" -> "D_9h",
    "schur_multiplier" -> <|
      "invariants" -> {2},
      "order" -> 2,
      "other_classes" -> 0,
      "spinor_class" -> "nontrivial"
    |>,
    "symmetry_number" -> 18,
    "type" -> "III"
  |>,
  "invariants" -> <|
    "hilbert_series" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1}|>,
    "polynomial_ring" -> True,
    "polynomials" -> {
      <|
        "degree" -> 2,
        "generator" -> True,
        "poly" -> <|"0,0,2" -> 1, "0,2,0" -> 1, "2,0,0" -> 1|>,
        "primary" -> True
      |>,
      <|
        "degree" -> 2,
        "generator" -> True,
        "poly" -> <|"0,0,2" -> -2, "0,2,0" -> 1, "2,0,0" -> 1|>,
        "primary" -> True
      |>,
      <|
        "degree" -> 9,
        "generator" -> True,
        "poly" -> <|"1,8,0" -> 9, "3,6,0" -> -84, "5,4,0" -> 126, "7,2,0" -> -36, "9,0,0" -> 1|>,
        "primary" -> True
      |>
    },
    "vector_pairs" -> {
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 2|>,
          <|"a" -> 1, "b" -> 2, "count" -> 0|>,
          <|"a" -> 1, "b" -> 3, "count" -> 4|>,
          <|"a" -> 1, "b" -> 4, "count" -> 0|>,
          <|"a" -> 1, "b" -> 5, "count" -> 6|>,
          <|"a" -> 2, "b" -> 1, "count" -> 0|>,
          <|"a" -> 2, "b" -> 2, "count" -> 6|>,
          <|"a" -> 2, "b" -> 3, "count" -> 0|>,
          <|"a" -> 2, "b" -> 4, "count" -> 10|>,
          <|"a" -> 3, "b" -> 1, "count" -> 4|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 10|>,
          <|"a" -> 4, "b" -> 1, "count" -> 0|>,
          <|"a" -> 4, "b" -> 2, "count" -> 10|>,
          <|"a" -> 5, "b" -> 1, "count" -> 6|>
        },
        "kinds" -> {"polar", "polar"},
        "polynomials" -> {
          <|
            "a" -> 1,
            "b" -> 1,
            "basis" -> {<|"0,1,0;0,1,0" -> 1, "1,0,0;1,0,0" -> 1|>, <|"0,0,1;0,0,1" -> 1|>}
          |>,
          <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
          <|
            "a" -> 1,
            "b" -> 3,
            "basis" -> {
              <|"0,1,0;0,3,0" -> 1, "0,1,0;2,1,0" -> 1, "1,0,0;1,2,0" -> 1, "1,0,0;3,0,0" -> 1|>,
              <|"0,1,0;0,1,2" -> 1, "1,0,0;1,0,2" -> 1|>,
              <|"0,0,1;0,2,1" -> 1, "0,0,1;2,0,1" -> 1|>,
              <|"0,0,1;0,0,3" -> 1|>
            }
          |>,
          <|"a" -> 2, "b" -> 1, "basis" -> {}|>,
          <|
            "a" -> 2,
            "b" -> 2,
            "basis" -> {
              <|"0,2,0;0,2,0" -> 1, "1,1,0;1,1,0" -> 2, "2,0,0;2,0,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|
            "a" -> 3,
            "b" -> 1,
            "basis" -> {
              <|"0,3,0;0,1,0" -> 1, "1,2,0;1,0,0" -> 1, "2,1,0;0,1,0" -> 1, "3,0,0;1,0,0" -> 1|>,
              <|"0,2,1;0,0,1" -> 1, "2,0,1;0,0,1" -> 1|>,
              <|"0,1,2;0,1,0" -> 1, "1,0,2;1,0,0" -> 1|>,
              <|"0,0,3;0,0,1" -> 1|>
            }
          |>
        }
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 0|>,
          <|"a" -> 1, "b" -> 2, "count" -> 0|>,
          <|"a" -> 1, "b" -> 3, "count" -> 0|>,
          <|"a" -> 1, "b" -> 4, "count" -> 0|>,
          <|"a" -> 1, "b" -> 5, "count" -> 0|>,
          <|"a" -> 2, "b" -> 1, "count" -> 1|>,
          <|"a" -> 2, "b" -> 2, "count" -> 6|>,
          <|"a" -> 2, "b" -> 3, "count" -> 3|>,
          <|"a" -> 2, "b" -> 4, "count" -> 10|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 2|>,
          <|"a" -> 4, "b" -> 2, "count" -> 10|>,
          <|"a" -> 5, "b" -> 1, "count" -> 0|>
        },
        "kinds" -> {"polar", "axial"},
        "polynomials" -> {
          <|"a" -> 1, "b" -> 1, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 3, "basis" -> {}|>,
          <|"a" -> 2, "b" -> 1, "basis" -> {<|"0,1,1;1,0,0" -> -1, "1,0,1;0,1,0" -> 1|>}|>,
          <|
            "a" -> 2,
            "b" -> 2,
            "basis" -> {
              <|"0,2,0;0,2,0" -> 1, "1,1,0;1,1,0" -> 2, "2,0,0;2,0,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|"a" -> 3, "b" -> 1, "basis" -> {}|>
        }
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 2|>,
          <|"a" -> 1, "b" -> 2, "count" -> 1|>,
          <|"a" -> 1, "b" -> 3, "count" -> 4|>,
          <|"a" -> 1, "b" -> 4, "count" -> 2|>,
          <|"a" -> 1, "b" -> 5, "count" -> 6|>,
          <|"a" -> 2, "b" -> 1, "count" -> 1|>,
          <|"a" -> 2, "b" -> 2, "count" -> 6|>,
          <|"a" -> 2, "b" -> 3, "count" -> 3|>,
          <|"a" -> 2, "b" -> 4, "count" -> 10|>,
          <|"a" -> 3, "b" -> 1, "count" -> 4|>,
          <|"a" -> 3, "b" -> 2, "count" -> 3|>,
          <|"a" -> 3, "b" -> 3, "count" -> 10|>,
          <|"a" -> 4, "b" -> 1, "count" -> 2|>,
          <|"a" -> 4, "b" -> 2, "count" -> 10|>,
          <|"a" -> 5, "b" -> 1, "count" -> 6|>
        },
        "kinds" -> {"axial", "axial"},
        "polynomials" -> {
          <|
            "a" -> 1,
            "b" -> 1,
            "basis" -> {<|"0,1,0;0,1,0" -> 1, "1,0,0;1,0,0" -> 1|>, <|"0,0,1;0,0,1" -> 1|>}
          |>,
          <|"a" -> 1, "b" -> 2, "basis" -> {<|"0,1,0;1,0,1" -> -1, "1,0,0;0,1,1" -> 1|>}|>,
          <|
            "a" -> 1,
            "b" -> 3,
            "basis" -> {
              <|"0,1,0;0,3,0" -> 1, "0,1,0;2,1,0" -> 1, "1,0,0;1,2,0" -> 1, "1,0,0;3,0,0" -> 1|>,
              <|"0,1,0;0,1,2" -> 1, "1,0,0;1,0,2" -> 1|>,
              <|"0,0,1;0,2,1" -> 1, "0,0,1;2,0,1" -> 1|>,
              <|"0,0,1;0,0,3" -> 1|>
            }
          |>,
          <|"a" -> 2, "b" -> 1, "basis" -> {<|"0,1,1;1,0,0" -> -1, "1,0,1;0,1,0" -> 1|>}|>,
          <|
            "a" -> 2,
            "b" -> 2,
            "basis" -> {
              <|"0,2,0;0,2,0" -> 1, "1,1,0;1,1,0" -> 2, "2,0,0;2,0,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|
            "a" -> 3,
            "b" -> 1,
            "basis" -> {
              <|"0,3,0;0,1,0" -> 1, "1,2,0;1,0,0" -> 1, "2,1,0;0,1,0" -> 1, "3,0,0;1,0,0" -> 1|>,
              <|"0,2,1;0,0,1" -> 1, "2,0,1;0,0,1" -> 1|>,
              <|"0,1,2;0,1,0" -> 1, "1,0,2;1,0,0" -> 1|>,
              <|"0,0,3;0,0,1" -> 1|>
            }
          |>
        }
      |>
    }
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/D9h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 1,
        "level" -> "A1p",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A2p",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E1p",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E2p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 2,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E2p",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E4p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3p",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E3p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 1}|>,
          "polar" -> <|"count" -> {1, 0, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E4p",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1, 2}, "polar" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 1, 1, 1}|>,
          "polar" -> <|"count" -> {1, 1, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {1, 9}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A1pp",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A2pp",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E1pp",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E2p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 2,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E2pp",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E4p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3pp",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E3p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 1}|>,
          "polar" -> <|"count" -> {1, 0, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E4pp",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1p", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1, 2}, "polar" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 1, 1, 1}|>,
          "polar" -> <|"count" -> {1, 1, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {1, 9}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 3,
        "level" -> "D(1)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 2|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 2|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 5,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 3, 0, 4, 0}|>,
          "polar" -> <|"count" -> {2, 0, 5, 0, 5}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 3, 0, 1, 0, 0, 0, 0, 3, 0, 2}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {2, 0, 3, 0, 0, 0, 0, 1, 0, 3}|>
        |>
      |>,
      <|
        "dimension" -> 5,
        "level" -> "D(2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 3|>,
            <|"irrep" -> "A2p", "multiplicity" -> 2|>,
            <|"irrep" -> "E2p", "multiplicity" -> 3|>,
            <|"irrep" -> "E4p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 4|>,
            <|"irrep" -> "E3pp", "multiplicity" -> 2|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 10,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 6, 0, 11, 0}|>,
          "polar" -> <|"count" -> {3, 0, 10, 0, 13}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 6, 0, 5, 0, 1, 3, 0, 7, 0, 3}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {3, 0, 7, 0, 3, 1, 0, 5, 0, 6}|>
        |>
      |>
    }
  |>,
  "orbifold" -> <|
    "area" -> {1, 9},
    "cone_points" -> {},
    "cross_cap" -> False,
    "euler_characteristic" -> {1, 18},
    "generic" -> <|"orbit" -> 0, "stabilizer_node" -> "n00"|>,
    "mirror" -> <|
      "arcs" -> {
        <|"orbit" -> 2, "side" -> 0, "stabilizer_node" -> "n03"|>,
        <|"orbit" -> 1, "side" -> 1, "stabilizer_node" -> "n02"|>,
        <|"orbit" -> 2, "side" -> 2, "stabilizer_node" -> "n03"|>
      },
      "corners" -> {
        <|
          "direction" -> {0, 0, 1},
          "orbit" -> 4,
          "order" -> 9,
          "stabilizer_node" -> "n13",
          "vertex" -> 0
        |>,
        <|
          "direction" -> {1, 0, 0},
          "orbit" -> 3,
          "order" -> 2,
          "stabilizer_node" -> "n05",
          "vertex" -> 1
        |>,
        <|
          "direction" -> {
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          "orbit" -> 3,
          "order" -> 2,
          "stabilizer_node" -> "n05",
          "vertex" -> 2
        |>
      }
    |>,
    "orientable" -> False,
    "orientation_space" -> <|
      "base" -> "rotation/D9#/orbifold",
      "seifert" -> <|
        "b" -> -2,
        "base_orientable" -> True,
        "euler_number" -> {1, 9},
        "fibers" -> {
          <|"alpha" -> 9, "beta" -> 8, "cone_point" -> 0|>,
          <|"alpha" -> 2, "beta" -> 1, "cone_point" -> 1|>,
          <|"alpha" -> 2, "beta" -> 1, "cone_point" -> 2|>
        },
        "first_homology_order" -> 4,
        "genus" -> 0
      |>,
      "sheets" -> 2
    |>,
    "presentation" -> <|
      "generators" -> {
        <|"element" -> 27, "side" -> 0|>,
        <|"element" -> 18, "side" -> 1|>,
        <|"element" -> 28, "side" -> 2|>
      },
      "relators" -> {
        <|"power" -> 2, "side" -> 0, "word" -> {{0, 1}}|>,
        <|"power" -> 2, "side" -> 1, "word" -> {{1, 1}}|>,
        <|"power" -> 2, "side" -> 2, "word" -> {{2, 1}}|>,
        <|"power" -> 9, "vertex_class" -> 0, "word" -> {{2, 1}, {0, 1}}|>,
        <|"power" -> 2, "vertex_class" -> 1, "word" -> {{0, 1}, {1, 1}}|>,
        <|"power" -> 2, "vertex_class" -> 2, "word" -> {{1, 1}, {2, 1}}|>
      }
    |>,
    "region" -> <|
      "angles" -> {{1, 9}, {1, 2}, {1, 2}},
      "contains" -> <|
        "direction" -> {
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
          (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
          4
        },
        "element" -> 29
      |>,
      "sides" -> {
        <|
          "element" -> 27,
          "from" -> 0,
          "kind" -> "mirror",
          "normal" -> {0, 1, 0},
          "partner" -> 0,
          "sense" -> "same",
          "to" -> 1
        |>,
        <|
          "element" -> 18,
          "from" -> 1,
          "kind" -> "mirror",
          "normal" -> {0, 0, 1},
          "partner" -> 1,
          "sense" -> "same",
          "to" -> 2
        |>,
        <|
          "element" -> 28,
          "from" -> 2,
          "kind" -> "mirror",
          "normal" -> {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            0
          },
          "partner" -> 2,
          "sense" -> "same",
          "to" -> 0
        |>
      },
      "vertex_classes" -> {
        <|"angle_sum" -> {1, 9}, "order" -> 9, "stratum" -> "corner", "vertices" -> {0}|>,
        <|"angle_sum" -> {1, 2}, "order" -> 2, "stratum" -> "corner", "vertices" -> {1}|>,
        <|"angle_sum" -> {1, 2}, "order" -> 2, "stratum" -> "corner", "vertices" -> {2}|>
      },
      "vertices" -> {
        {0, 0, 1},
        {1, 0, 0},
        {
          (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
          (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
          0
        }
      }
    |>,
    "surface" -> "disk",
    "symbol" -> "rotation/D9h#/group/orbifold"
  |>,
  "permutation_representations" -> <|
    "actions" -> {
      <|
        "class_cycle_types" -> {
          {{1, 36}},
          {{9, 4}},
          {{9, 4}},
          {{3, 12}},
          {{9, 4}},
          {{2, 18}},
          {{2, 18}},
          {{18, 2}},
          {{18, 2}},
          {{6, 6}},
          {{18, 2}},
          {{2, 18}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "degree" -> 36,
        "fixed_dimension" -> 3,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9, 19, 21, 18, 23, 20, 25, 22, 26, 24, 28, 29, 30, 31, 32, 33, 34, 35, 27},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16, 20, 18, 22, 19, 24, 21, 26, 23, 25, 35, 27, 28, 29, 30, 31, 32, 33, 34},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10, 21, 23, 19, 25, 18, 26, 20, 24, 22, 29, 30, 31, 32, 33, 34, 35, 27, 28},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15, 22, 20, 24, 18, 26, 19, 25, 21, 23, 34, 35, 27, 28, 29, 30, 31, 32, 33},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11, 23, 25, 21, 26, 19, 24, 18, 22, 20, 30, 31, 32, 33, 34, 35, 27, 28, 29},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14, 24, 22, 26, 20, 25, 18, 23, 19, 21, 33, 34, 35, 27, 28, 29, 30, 31, 32},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12, 25, 26, 23, 24, 21, 22, 19, 20, 18, 31, 32, 33, 34, 35, 27, 28, 29, 30},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13, 26, 24, 25, 22, 23, 20, 21, 18, 19, 32, 33, 34, 35, 27, 28, 29, 30, 31},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1, 27, 35, 28, 34, 29, 33, 30, 32, 31, 18, 20, 22, 24, 26, 25, 23, 21, 19},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3, 28, 27, 29, 35, 30, 34, 31, 33, 32, 19, 18, 20, 22, 24, 26, 25, 23, 21},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5, 29, 28, 30, 27, 31, 35, 32, 34, 33, 21, 19, 18, 20, 22, 24, 26, 25, 23},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7, 30, 29, 31, 28, 32, 27, 33, 35, 34, 23, 21, 19, 18, 20, 22, 24, 26, 25},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8, 31, 30, 32, 29, 33, 28, 34, 27, 35, 25, 23, 21, 19, 18, 20, 22, 24, 26},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6, 32, 31, 33, 30, 34, 29, 35, 28, 27, 26, 25, 23, 21, 19, 18, 20, 22, 24},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4, 33, 32, 34, 31, 35, 30, 27, 29, 28, 24, 26, 25, 23, 21, 19, 18, 20, 22},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2, 34, 33, 35, 32, 27, 31, 28, 30, 29, 22, 24, 26, 25, 23, 21, 19, 18, 20},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0, 35, 34, 27, 33, 28, 32, 29, 31, 30, 20, 22, 24, 26, 25, 23, 21, 19, 18},
          {18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {19, 21, 18, 23, 20, 25, 22, 26, 24, 28, 29, 30, 31, 32, 33, 34, 35, 27, 1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {20, 18, 22, 19, 24, 21, 26, 23, 25, 35, 27, 28, 29, 30, 31, 32, 33, 34, 2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {21, 23, 19, 25, 18, 26, 20, 24, 22, 29, 30, 31, 32, 33, 34, 35, 27, 28, 3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {22, 20, 24, 18, 26, 19, 25, 21, 23, 34, 35, 27, 28, 29, 30, 31, 32, 33, 4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {23, 25, 21, 26, 19, 24, 18, 22, 20, 30, 31, 32, 33, 34, 35, 27, 28, 29, 5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {24, 22, 26, 20, 25, 18, 23, 19, 21, 33, 34, 35, 27, 28, 29, 30, 31, 32, 6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {25, 26, 23, 24, 21, 22, 19, 20, 18, 31, 32, 33, 34, 35, 27, 28, 29, 30, 7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {26, 24, 25, 22, 23, 20, 21, 18, 19, 32, 33, 34, 35, 27, 28, 29, 30, 31, 8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {27, 35, 28, 34, 29, 33, 30, 32, 31, 18, 20, 22, 24, 26, 25, 23, 21, 19, 9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {28, 27, 29, 35, 30, 34, 31, 33, 32, 19, 18, 20, 22, 24, 26, 25, 23, 21, 10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {29, 28, 30, 27, 31, 35, 32, 34, 33, 21, 19, 18, 20, 22, 24, 26, 25, 23, 11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {30, 29, 31, 28, 32, 27, 33, 35, 34, 23, 21, 19, 18, 20, 22, 24, 26, 25, 12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {31, 30, 32, 29, 33, 28, 34, 27, 35, 25, 23, 21, 19, 18, 20, 22, 24, 26, 13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {32, 31, 33, 30, 34, 29, 35, 28, 27, 26, 25, 23, 21, 19, 18, 20, 22, 24, 14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {33, 32, 34, 31, 35, 30, 27, 29, 28, 24, 26, 25, 23, 21, 19, 18, 20, 22, 15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {34, 33, 35, 32, 27, 31, 28, 30, 29, 22, 24, 26, 25, 23, 21, 19, 18, 20, 16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {35, 34, 27, 33, 28, 32, 29, 31, 30, 20, 22, 24, 26, 25, 23, 21, 19, 18, 17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0}
        },
        "seed" -> {1, 2, 4},
        "shape" -> <|"reason" -> "depends-on-the-point", "value" -> Null|>,
        "subgroup_node" -> "n00",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}},
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "degree" -> 18,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0}
        },
        "seed" -> {1, 2, 0},
        "shape" -> <|"reason" -> "depends-on-the-point", "value" -> Null|>,
        "subgroup_node" -> "n02",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}},
          {{2, 9}},
          {{18, 1}},
          {{18, 1}},
          {{6, 3}},
          {{18, 1}},
          {{1, 2}, {2, 8}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "degree" -> 18,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0},
          {9, 10, 17, 11, 16, 12, 15, 13, 14, 0, 1, 3, 5, 7, 8, 6, 4, 2},
          {10, 11, 9, 12, 17, 13, 16, 14, 15, 1, 3, 5, 7, 8, 6, 4, 2, 0},
          {17, 9, 16, 10, 15, 11, 14, 12, 13, 2, 0, 1, 3, 5, 7, 8, 6, 4},
          {11, 12, 10, 13, 9, 14, 17, 15, 16, 3, 5, 7, 8, 6, 4, 2, 0, 1},
          {16, 17, 15, 9, 14, 10, 13, 11, 12, 4, 2, 0, 1, 3, 5, 7, 8, 6},
          {12, 13, 11, 14, 10, 15, 9, 16, 17, 5, 7, 8, 6, 4, 2, 0, 1, 3},
          {15, 16, 14, 17, 13, 9, 12, 10, 11, 6, 4, 2, 0, 1, 3, 5, 7, 8},
          {13, 14, 12, 15, 11, 16, 10, 17, 9, 7, 8, 6, 4, 2, 0, 1, 3, 5},
          {14, 15, 13, 16, 12, 17, 11, 9, 10, 8, 6, 4, 2, 0, 1, 3, 5, 7},
          {0, 2, 1, 4, 3, 6, 5, 8, 7, 9, 17, 16, 15, 14, 13, 12, 11, 10},
          {1, 0, 3, 2, 5, 4, 7, 6, 8, 10, 9, 17, 16, 15, 14, 13, 12, 11},
          {3, 1, 5, 0, 7, 2, 8, 4, 6, 11, 10, 9, 17, 16, 15, 14, 13, 12},
          {5, 3, 7, 1, 8, 0, 6, 2, 4, 12, 11, 10, 9, 17, 16, 15, 14, 13},
          {7, 5, 8, 3, 6, 1, 4, 0, 2, 13, 12, 11, 10, 9, 17, 16, 15, 14},
          {8, 7, 6, 5, 4, 3, 2, 1, 0, 14, 13, 12, 11, 10, 9, 17, 16, 15},
          {6, 8, 4, 7, 2, 5, 0, 3, 1, 15, 14, 13, 12, 11, 10, 9, 17, 16},
          {4, 6, 2, 8, 0, 7, 1, 5, 3, 16, 15, 14, 13, 12, 11, 10, 9, 17},
          {2, 4, 0, 6, 1, 8, 3, 7, 5, 17, 16, 15, 14, 13, 12, 11, 10, 9}
        },
        "seed" -> {1, 0, 2},
        "shape" -> "prism",
        "subgroup_node" -> "n03",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 9}},
          {{9, 1}},
          {{9, 1}},
          {{3, 3}},
          {{9, 1}},
          {{1, 1}, {2, 4}},
          {{1, 9}},
          {{9, 1}},
          {{9, 1}},
          {{3, 3}},
          {{9, 1}},
          {{1, 1}, {2, 4}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
        "degree" -> 9,
        "fixed_dimension" -> 1,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8},
          {1, 3, 0, 5, 2, 7, 4, 8, 6},
          {2, 0, 4, 1, 6, 3, 8, 5, 7},
          {3, 5, 1, 7, 0, 8, 2, 6, 4},
          {4, 2, 6, 0, 8, 1, 7, 3, 5},
          {5, 7, 3, 8, 1, 6, 0, 4, 2},
          {6, 4, 8, 2, 7, 0, 5, 1, 3},
          {7, 8, 5, 6, 3, 4, 1, 2, 0},
          {8, 6, 7, 4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 6, 5, 8, 7},
          {1, 0, 3, 2, 5, 4, 7, 6, 8},
          {3, 1, 5, 0, 7, 2, 8, 4, 6},
          {5, 3, 7, 1, 8, 0, 6, 2, 4},
          {7, 5, 8, 3, 6, 1, 4, 0, 2},
          {8, 7, 6, 5, 4, 3, 2, 1, 0},
          {6, 8, 4, 7, 2, 5, 0, 3, 1},
          {4, 6, 2, 8, 0, 7, 1, 5, 3},
          {2, 4, 0, 6, 1, 8, 3, 7, 5},
          {0, 1, 2, 3, 4, 5, 6, 7, 8},
          {1, 3, 0, 5, 2, 7, 4, 8, 6},
          {2, 0, 4, 1, 6, 3, 8, 5, 7},
          {3, 5, 1, 7, 0, 8, 2, 6, 4},
          {4, 2, 6, 0, 8, 1, 7, 3, 5},
          {5, 7, 3, 8, 1, 6, 0, 4, 2},
          {6, 4, 8, 2, 7, 0, 5, 1, 3},
          {7, 8, 5, 6, 3, 4, 1, 2, 0},
          {8, 6, 7, 4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 6, 5, 8, 7},
          {1, 0, 3, 2, 5, 4, 7, 6, 8},
          {3, 1, 5, 0, 7, 2, 8, 4, 6},
          {5, 3, 7, 1, 8, 0, 6, 2, 4},
          {7, 5, 8, 3, 6, 1, 4, 0, 2},
          {8, 7, 6, 5, 4, 3, 2, 1, 0},
          {6, 8, 4, 7, 2, 5, 0, 3, 1},
          {4, 6, 2, 8, 0, 7, 1, 5, 3},
          {2, 4, 0, 6, 1, 8, 3, 7, 5}
        },
        "seed" -> {1, 0, 0},
        "shape" -> "regular polygon",
        "subgroup_node" -> "n05",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}}
        },
        "cosets" -> {0, 9},
        "degree" -> 2,
        "fixed_dimension" -> 1,
        "images" -> {
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1}
        },
        "seed" -> {0, 0, 1},
        "shape" -> "segment",
        "subgroup_node" -> "n13",
        "uniform_shapes" -> {}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}}
        },
        "cosets" -> {0},
        "degree" -> 1,
        "fixed_dimension" -> 0,
        "images" -> {
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0}
        },
        "seed" -> {0, 0, 0},
        "shape" -> "point",
        "subgroup_node" -> "n14",
        "uniform_shapes" -> {}
      |>
    },
    "figures" -> {
      <|
        "class_cycle_types" -> {
          {{1, 36}},
          {{9, 4}},
          {{9, 4}},
          {{3, 12}},
          {{9, 4}},
          {{2, 18}},
          {{2, 18}},
          {{18, 2}},
          {{18, 2}},
          {{6, 6}},
          {{18, 2}},
          {{2, 18}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0},
          {1},
          {2},
          {3},
          {4},
          {5},
          {6},
          {7},
          {8},
          {9},
          {10},
          {11},
          {12},
          {13},
          {14},
          {15},
          {16},
          {17},
          {18},
          {19},
          {20},
          {21},
          {22},
          {23},
          {24},
          {25},
          {26},
          {27},
          {28},
          {29},
          {30},
          {31},
          {32},
          {33},
          {34},
          {35}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "degree" -> 36,
        "figure" -> <|"kind" -> "point", "orbit" -> 0, "vector" -> {1, 2, 4}|>,
        "hands" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        },
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9, 19, 21, 18, 23, 20, 25, 22, 26, 24, 28, 29, 30, 31, 32, 33, 34, 35, 27},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16, 20, 18, 22, 19, 24, 21, 26, 23, 25, 35, 27, 28, 29, 30, 31, 32, 33, 34},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10, 21, 23, 19, 25, 18, 26, 20, 24, 22, 29, 30, 31, 32, 33, 34, 35, 27, 28},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15, 22, 20, 24, 18, 26, 19, 25, 21, 23, 34, 35, 27, 28, 29, 30, 31, 32, 33},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11, 23, 25, 21, 26, 19, 24, 18, 22, 20, 30, 31, 32, 33, 34, 35, 27, 28, 29},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14, 24, 22, 26, 20, 25, 18, 23, 19, 21, 33, 34, 35, 27, 28, 29, 30, 31, 32},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12, 25, 26, 23, 24, 21, 22, 19, 20, 18, 31, 32, 33, 34, 35, 27, 28, 29, 30},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13, 26, 24, 25, 22, 23, 20, 21, 18, 19, 32, 33, 34, 35, 27, 28, 29, 30, 31},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1, 27, 35, 28, 34, 29, 33, 30, 32, 31, 18, 20, 22, 24, 26, 25, 23, 21, 19},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3, 28, 27, 29, 35, 30, 34, 31, 33, 32, 19, 18, 20, 22, 24, 26, 25, 23, 21},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5, 29, 28, 30, 27, 31, 35, 32, 34, 33, 21, 19, 18, 20, 22, 24, 26, 25, 23},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7, 30, 29, 31, 28, 32, 27, 33, 35, 34, 23, 21, 19, 18, 20, 22, 24, 26, 25},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8, 31, 30, 32, 29, 33, 28, 34, 27, 35, 25, 23, 21, 19, 18, 20, 22, 24, 26},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6, 32, 31, 33, 30, 34, 29, 35, 28, 27, 26, 25, 23, 21, 19, 18, 20, 22, 24},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4, 33, 32, 34, 31, 35, 30, 27, 29, 28, 24, 26, 25, 23, 21, 19, 18, 20, 22},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2, 34, 33, 35, 32, 27, 31, 28, 30, 29, 22, 24, 26, 25, 23, 21, 19, 18, 20},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0, 35, 34, 27, 33, 28, 32, 29, 31, 30, 20, 22, 24, 26, 25, 23, 21, 19, 18},
          {18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {19, 21, 18, 23, 20, 25, 22, 26, 24, 28, 29, 30, 31, 32, 33, 34, 35, 27, 1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {20, 18, 22, 19, 24, 21, 26, 23, 25, 35, 27, 28, 29, 30, 31, 32, 33, 34, 2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {21, 23, 19, 25, 18, 26, 20, 24, 22, 29, 30, 31, 32, 33, 34, 35, 27, 28, 3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {22, 20, 24, 18, 26, 19, 25, 21, 23, 34, 35, 27, 28, 29, 30, 31, 32, 33, 4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {23, 25, 21, 26, 19, 24, 18, 22, 20, 30, 31, 32, 33, 34, 35, 27, 28, 29, 5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {24, 22, 26, 20, 25, 18, 23, 19, 21, 33, 34, 35, 27, 28, 29, 30, 31, 32, 6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {25, 26, 23, 24, 21, 22, 19, 20, 18, 31, 32, 33, 34, 35, 27, 28, 29, 30, 7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {26, 24, 25, 22, 23, 20, 21, 18, 19, 32, 33, 34, 35, 27, 28, 29, 30, 31, 8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {27, 35, 28, 34, 29, 33, 30, 32, 31, 18, 20, 22, 24, 26, 25, 23, 21, 19, 9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {28, 27, 29, 35, 30, 34, 31, 33, 32, 19, 18, 20, 22, 24, 26, 25, 23, 21, 10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {29, 28, 30, 27, 31, 35, 32, 34, 33, 21, 19, 18, 20, 22, 24, 26, 25, 23, 11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {30, 29, 31, 28, 32, 27, 33, 35, 34, 23, 21, 19, 18, 20, 22, 24, 26, 25, 12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {31, 30, 32, 29, 33, 28, 34, 27, 35, 25, 23, 21, 19, 18, 20, 22, 24, 26, 13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {32, 31, 33, 30, 34, 29, 35, 28, 27, 26, 25, 23, 21, 19, 18, 20, 22, 24, 14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {33, 32, 34, 31, 35, 30, 27, 29, 28, 24, 26, 25, 23, 21, 19, 18, 20, 22, 15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {34, 33, 35, 32, 27, 31, 28, 30, 29, 22, 24, 26, 25, 23, 21, 19, 18, 20, 16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {35, 34, 27, 33, 28, 32, 29, 31, 30, 20, 22, 24, 26, 25, 23, 21, 19, 18, 17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (16/21 + 5/42 Exp[2 Pi I/9] + -5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 2,
            "cos" -> (16/21 + 5/42 Exp[2 Pi I/9] + -5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 3,
            "cos" -> (16/21 + -5/42 Exp[2 Pi I/9] + 5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 4,
            "cos" -> (16/21 + -5/42 Exp[2 Pi I/9] + 5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|"copy" -> 5, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (9/14), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (16/21 + 5/42 Exp[2 Pi I 4/9] + 5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 8,
            "cos" -> (16/21 + 5/42 Exp[2 Pi I 4/9] + 5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|"copy" -> 9, "cos" -> (-19/21), "size" -> 1|>,
          <|
            "copy" -> 10,
            "cos" -> (-16/21 + 2/21 Exp[2 Pi I/36] + -1/14 Exp[2 Pi I 2/36] + -1/14 Exp[2 Pi I 4/36] + 2/21 Exp[2 Pi I 5/36] + -2/21 Exp[2 Pi I 7/36] + 1/14 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 11,
            "cos" -> (-16/21 + 2/21 Exp[2 Pi I/36] + 2/21 Exp[2 Pi I 5/36] + -1/14 Exp[2 Pi I 8/36] + 1/14 Exp[2 Pi I 10/36] + -2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 12,
            "cos" -> (-29/42 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 13,
            "cos" -> (-16/21 + 1/14 Exp[2 Pi I 2/36] + 1/14 Exp[2 Pi I 4/36] + 2/21 Exp[2 Pi I 7/36] + -1/14 Exp[2 Pi I 10/36] + -2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 14,
            "cos" -> (-16/21 + 1/14 Exp[2 Pi I 2/36] + 1/14 Exp[2 Pi I 4/36] + -2/21 Exp[2 Pi I 7/36] + -1/14 Exp[2 Pi I 10/36] + 2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 15,
            "cos" -> (-29/42 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 16,
            "cos" -> (-16/21 + -2/21 Exp[2 Pi I/36] + -2/21 Exp[2 Pi I 5/36] + -1/14 Exp[2 Pi I 8/36] + 1/14 Exp[2 Pi I 10/36] + 2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 17,
            "cos" -> (-16/21 + -2/21 Exp[2 Pi I/36] + -1/14 Exp[2 Pi I 2/36] + -1/14 Exp[2 Pi I 4/36] + -2/21 Exp[2 Pi I 5/36] + 2/21 Exp[2 Pi I 7/36] + 1/14 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>,
          <|"copy" -> 18, "cos" -> (-11/21), "size" -> 1|>,
          <|
            "copy" -> 19,
            "cos" -> (-16/21 + 5/42 Exp[2 Pi I/9] + -5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 20,
            "cos" -> (-16/21 + 5/42 Exp[2 Pi I/9] + -5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 21,
            "cos" -> (-16/21 + -5/42 Exp[2 Pi I/9] + 5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 22,
            "cos" -> (-16/21 + -5/42 Exp[2 Pi I/9] + 5/42 Exp[2 Pi I 2/9] + -5/42 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|"copy" -> 23, "cos" -> (-37/42), "size" -> 1|>,
          <|"copy" -> 24, "cos" -> (-37/42), "size" -> 1|>,
          <|
            "copy" -> 25,
            "cos" -> (-16/21 + 5/42 Exp[2 Pi I 4/9] + 5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 26,
            "cos" -> (-16/21 + 5/42 Exp[2 Pi I 4/9] + 5/42 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|"copy" -> 27, "cos" -> (13/21), "size" -> 1|>,
          <|
            "copy" -> 28,
            "cos" -> (16/21 + 2/21 Exp[2 Pi I/36] + -1/14 Exp[2 Pi I 2/36] + -1/14 Exp[2 Pi I 4/36] + 2/21 Exp[2 Pi I 5/36] + -2/21 Exp[2 Pi I 7/36] + 1/14 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 29,
            "cos" -> (16/21 + 2/21 Exp[2 Pi I/36] + 2/21 Exp[2 Pi I 5/36] + -1/14 Exp[2 Pi I 8/36] + 1/14 Exp[2 Pi I 10/36] + -2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 30,
            "cos" -> (5/6 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 31,
            "cos" -> (16/21 + 1/14 Exp[2 Pi I 2/36] + 1/14 Exp[2 Pi I 4/36] + 2/21 Exp[2 Pi I 7/36] + -1/14 Exp[2 Pi I 10/36] + -2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 32,
            "cos" -> (16/21 + 1/14 Exp[2 Pi I 2/36] + 1/14 Exp[2 Pi I 4/36] + -2/21 Exp[2 Pi I 7/36] + -1/14 Exp[2 Pi I 10/36] + 2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 33,
            "cos" -> (5/6 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 34,
            "cos" -> (16/21 + -2/21 Exp[2 Pi I/36] + -2/21 Exp[2 Pi I 5/36] + -1/14 Exp[2 Pi I 8/36] + 1/14 Exp[2 Pi I 10/36] + 2/21 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 35,
            "cos" -> (16/21 + -2/21 Exp[2 Pi I/36] + -1/14 Exp[2 Pi I 2/36] + -1/14 Exp[2 Pi I 4/36] + -2/21 Exp[2 Pi I 5/36] + 2/21 Exp[2 Pi I 7/36] + 1/14 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>
        },
        "rank" -> 36,
        "site_node" -> "n00",
        "subgroup_node" -> "n00",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 4},
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            4
          },
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            4
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            4
          },
          {1, -2, -4},
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            -4
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            -4
          },
          {1, 2, -4},
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            -4
          },
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            -4
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            -4
          },
          {1, -2, 4},
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            4
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            4
          },
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            4
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{1, 2}, {2, 8}},
          {{2, 9}},
          {{18, 1}},
          {{18, 1}},
          {{6, 3}},
          {{18, 1}},
          {{2, 9}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1},
          {2, 3},
          {4, 5},
          {6, 7},
          {8, 9},
          {10, 11},
          {12, 13},
          {14, 15},
          {16, 17},
          {18, 19},
          {20, 21},
          {22, 23},
          {24, 25},
          {26, 27},
          {28, 29},
          {30, 31},
          {32, 33},
          {34, 35}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
        "degree" -> 18,
        "figure" -> <|"kind" -> "line", "vector" -> {0, 1, 2}|>,
        "hands" -> {{0, 1, 2, 3, 4, 5, 6, 7, 8}, {9, 10, 11, 12, 13, 14, 15, 16, 17}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 12, 9, 14, 11, 16, 13, 17, 15},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 11, 9, 13, 10, 15, 12, 17, 14, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 12, 14, 10, 16, 9, 17, 11, 15, 13},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 13, 11, 15, 9, 17, 10, 16, 12, 14},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 14, 16, 12, 17, 10, 15, 9, 13, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 13, 17, 11, 16, 9, 14, 10, 12},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 16, 17, 14, 15, 12, 13, 10, 11, 9},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 17, 15, 16, 13, 14, 11, 12, 9, 10},
          {0, 2, 1, 4, 3, 6, 5, 8, 7, 9, 11, 10, 13, 12, 15, 14, 17, 16},
          {1, 0, 3, 2, 5, 4, 7, 6, 8, 10, 9, 12, 11, 14, 13, 16, 15, 17},
          {3, 1, 5, 0, 7, 2, 8, 4, 6, 12, 10, 14, 9, 16, 11, 17, 13, 15},
          {5, 3, 7, 1, 8, 0, 6, 2, 4, 14, 12, 16, 10, 17, 9, 15, 11, 13},
          {7, 5, 8, 3, 6, 1, 4, 0, 2, 16, 14, 17, 12, 15, 10, 13, 9, 11},
          {8, 7, 6, 5, 4, 3, 2, 1, 0, 17, 16, 15, 14, 13, 12, 11, 10, 9},
          {6, 8, 4, 7, 2, 5, 0, 3, 1, 15, 17, 13, 16, 11, 14, 9, 12, 10},
          {4, 6, 2, 8, 0, 7, 1, 5, 3, 13, 15, 11, 17, 9, 16, 10, 14, 12},
          {2, 4, 0, 6, 1, 8, 3, 7, 5, 11, 13, 9, 15, 10, 17, 12, 16, 14},
          {9, 10, 11, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 12, 9, 14, 11, 16, 13, 17, 15, 1, 3, 0, 5, 2, 7, 4, 8, 6},
          {11, 9, 13, 10, 15, 12, 17, 14, 16, 2, 0, 4, 1, 6, 3, 8, 5, 7},
          {12, 14, 10, 16, 9, 17, 11, 15, 13, 3, 5, 1, 7, 0, 8, 2, 6, 4},
          {13, 11, 15, 9, 17, 10, 16, 12, 14, 4, 2, 6, 0, 8, 1, 7, 3, 5},
          {14, 16, 12, 17, 10, 15, 9, 13, 11, 5, 7, 3, 8, 1, 6, 0, 4, 2},
          {15, 13, 17, 11, 16, 9, 14, 10, 12, 6, 4, 8, 2, 7, 0, 5, 1, 3},
          {16, 17, 14, 15, 12, 13, 10, 11, 9, 7, 8, 5, 6, 3, 4, 1, 2, 0},
          {17, 15, 16, 13, 14, 11, 12, 9, 10, 8, 6, 7, 4, 5, 2, 3, 0, 1},
          {9, 11, 10, 13, 12, 15, 14, 17, 16, 0, 2, 1, 4, 3, 6, 5, 8, 7},
          {10, 9, 12, 11, 14, 13, 16, 15, 17, 1, 0, 3, 2, 5, 4, 7, 6, 8},
          {12, 10, 14, 9, 16, 11, 17, 13, 15, 3, 1, 5, 0, 7, 2, 8, 4, 6},
          {14, 12, 16, 10, 17, 9, 15, 11, 13, 5, 3, 7, 1, 8, 0, 6, 2, 4},
          {16, 14, 17, 12, 15, 10, 13, 9, 11, 7, 5, 8, 3, 6, 1, 4, 0, 2},
          {17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0},
          {15, 17, 13, 16, 11, 14, 9, 12, 10, 6, 8, 4, 7, 2, 5, 0, 3, 1},
          {13, 15, 11, 17, 9, 16, 10, 14, 12, 4, 6, 2, 8, 0, 7, 1, 5, 3},
          {11, 13, 9, 15, 10, 17, 12, 16, 14, 2, 4, 0, 6, 1, 8, 3, 7, 5}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (4/5 + 1/10 Exp[2 Pi I/9] + -1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|
            "copy" -> 3,
            "cos" -> (4/5 + -1/10 Exp[2 Pi I/9] + 1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 4/9]),
            "size" -> 2
          |>,
          <|"copy" -> 5, "cos" -> (7/10), "size" -> 2|>,
          <|
            "copy" -> 7,
            "cos" -> (4/5 + 1/10 Exp[2 Pi I 4/9] + 1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|"copy" -> 9, "cos" -> (3/5), "size" -> 1|>,
          <|
            "copy" -> 10,
            "cos" -> (4/5 + -1/10 Exp[2 Pi I/9] + 1/10 Exp[2 Pi I 2/9] + 1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|
            "copy" -> 12,
            "cos" -> (4/5 + 1/10 Exp[2 Pi I/9] + -1/10 Exp[2 Pi I 2/9] + 1/10 Exp[2 Pi I 4/9]),
            "size" -> 2
          |>,
          <|"copy" -> 14, "cos" -> (9/10), "size" -> 2|>,
          <|
            "copy" -> 16,
            "cos" -> (4/5 + -1/10 Exp[2 Pi I 4/9] + -1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>
        },
        "rank" -> 10,
        "site_node" -> "n00",
        "subgroup_node" -> "n01",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {0, -1, -2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {0, 1, -2},
          {0, -1, 2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}},
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}, {12}, {13}, {14}, {15}, {16}, {17}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "degree" -> 18,
        "figure" -> <|"kind" -> "point", "orbit" -> 1, "vector" -> {1, 2, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 2,
            "cos" -> (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 3,
            "cos" -> (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|
            "copy" -> 4,
            "cos" -> (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            "size" -> 1
          |>,
          <|"copy" -> 5, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 7, "cos" -> (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]), "size" -> 1|>,
          <|"copy" -> 8, "cos" -> (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]), "size" -> 1|>,
          <|"copy" -> 9, "cos" -> (-3/5), "size" -> 1|>,
          <|
            "copy" -> 10,
            "cos" -> (2/5 Exp[2 Pi I/36] + -3/10 Exp[2 Pi I 2/36] + -3/10 Exp[2 Pi I 4/36] + 2/5 Exp[2 Pi I 5/36] + -2/5 Exp[2 Pi I 7/36] + 3/10 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 11,
            "cos" -> (2/5 Exp[2 Pi I/36] + 2/5 Exp[2 Pi I 5/36] + -3/10 Exp[2 Pi I 8/36] + 3/10 Exp[2 Pi I 10/36] + -2/5 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 12,
            "cos" -> (3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 13,
            "cos" -> (3/10 Exp[2 Pi I 2/36] + 3/10 Exp[2 Pi I 4/36] + 2/5 Exp[2 Pi I 7/36] + -3/10 Exp[2 Pi I 10/36] + -2/5 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 14,
            "cos" -> (3/10 Exp[2 Pi I 2/36] + 3/10 Exp[2 Pi I 4/36] + -2/5 Exp[2 Pi I 7/36] + -3/10 Exp[2 Pi I 10/36] + 2/5 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 15,
            "cos" -> (3/10 + -4/5 Exp[2 Pi I/12] + 2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 16,
            "cos" -> (-2/5 Exp[2 Pi I/36] + -2/5 Exp[2 Pi I 5/36] + -3/10 Exp[2 Pi I 8/36] + 3/10 Exp[2 Pi I 10/36] + 2/5 Exp[2 Pi I 11/36]),
            "size" -> 1
          |>,
          <|
            "copy" -> 17,
            "cos" -> (-2/5 Exp[2 Pi I/36] + -3/10 Exp[2 Pi I 2/36] + -3/10 Exp[2 Pi I 4/36] + -2/5 Exp[2 Pi I 5/36] + 2/5 Exp[2 Pi I 7/36] + 3/10 Exp[2 Pi I 8/36]),
            "size" -> 1
          |>
        },
        "rank" -> 18,
        "site_node" -> "n02",
        "subgroup_node" -> "n02",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 0},
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {1, -2, 0},
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 18}},
          {{9, 2}},
          {{9, 2}},
          {{3, 6}},
          {{9, 2}},
          {{2, 9}},
          {{2, 9}},
          {{18, 1}},
          {{18, 1}},
          {{6, 3}},
          {{18, 1}},
          {{1, 2}, {2, 8}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}, {12}, {13}, {14}, {15}, {16}, {17}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "degree" -> 18,
        "figure" -> <|"kind" -> "point", "orbit" -> 2, "vector" -> {1, 0, 2}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          {1, 3, 0, 5, 2, 7, 4, 8, 6, 10, 11, 12, 13, 14, 15, 16, 17, 9},
          {2, 0, 4, 1, 6, 3, 8, 5, 7, 17, 9, 10, 11, 12, 13, 14, 15, 16},
          {3, 5, 1, 7, 0, 8, 2, 6, 4, 11, 12, 13, 14, 15, 16, 17, 9, 10},
          {4, 2, 6, 0, 8, 1, 7, 3, 5, 16, 17, 9, 10, 11, 12, 13, 14, 15},
          {5, 7, 3, 8, 1, 6, 0, 4, 2, 12, 13, 14, 15, 16, 17, 9, 10, 11},
          {6, 4, 8, 2, 7, 0, 5, 1, 3, 15, 16, 17, 9, 10, 11, 12, 13, 14},
          {7, 8, 5, 6, 3, 4, 1, 2, 0, 13, 14, 15, 16, 17, 9, 10, 11, 12},
          {8, 6, 7, 4, 5, 2, 3, 0, 1, 14, 15, 16, 17, 9, 10, 11, 12, 13},
          {9, 17, 10, 16, 11, 15, 12, 14, 13, 0, 2, 4, 6, 8, 7, 5, 3, 1},
          {10, 9, 11, 17, 12, 16, 13, 15, 14, 1, 0, 2, 4, 6, 8, 7, 5, 3},
          {11, 10, 12, 9, 13, 17, 14, 16, 15, 3, 1, 0, 2, 4, 6, 8, 7, 5},
          {12, 11, 13, 10, 14, 9, 15, 17, 16, 5, 3, 1, 0, 2, 4, 6, 8, 7},
          {13, 12, 14, 11, 15, 10, 16, 9, 17, 7, 5, 3, 1, 0, 2, 4, 6, 8},
          {14, 13, 15, 12, 16, 11, 17, 10, 9, 8, 7, 5, 3, 1, 0, 2, 4, 6},
          {15, 14, 16, 13, 17, 12, 9, 11, 10, 6, 8, 7, 5, 3, 1, 0, 2, 4},
          {16, 15, 17, 14, 9, 13, 10, 12, 11, 4, 6, 8, 7, 5, 3, 1, 0, 2},
          {17, 16, 9, 15, 10, 14, 11, 13, 12, 2, 4, 6, 8, 7, 5, 3, 1, 0},
          {9, 10, 17, 11, 16, 12, 15, 13, 14, 0, 1, 3, 5, 7, 8, 6, 4, 2},
          {10, 11, 9, 12, 17, 13, 16, 14, 15, 1, 3, 5, 7, 8, 6, 4, 2, 0},
          {17, 9, 16, 10, 15, 11, 14, 12, 13, 2, 0, 1, 3, 5, 7, 8, 6, 4},
          {11, 12, 10, 13, 9, 14, 17, 15, 16, 3, 5, 7, 8, 6, 4, 2, 0, 1},
          {16, 17, 15, 9, 14, 10, 13, 11, 12, 4, 2, 0, 1, 3, 5, 7, 8, 6},
          {12, 13, 11, 14, 10, 15, 9, 16, 17, 5, 7, 8, 6, 4, 2, 0, 1, 3},
          {15, 16, 14, 17, 13, 9, 12, 10, 11, 6, 4, 2, 0, 1, 3, 5, 7, 8},
          {13, 14, 12, 15, 11, 16, 10, 17, 9, 7, 8, 6, 4, 2, 0, 1, 3, 5},
          {14, 15, 13, 16, 12, 17, 11, 9, 10, 8, 6, 4, 2, 0, 1, 3, 5, 7},
          {0, 2, 1, 4, 3, 6, 5, 8, 7, 9, 17, 16, 15, 14, 13, 12, 11, 10},
          {1, 0, 3, 2, 5, 4, 7, 6, 8, 10, 9, 17, 16, 15, 14, 13, 12, 11},
          {3, 1, 5, 0, 7, 2, 8, 4, 6, 11, 10, 9, 17, 16, 15, 14, 13, 12},
          {5, 3, 7, 1, 8, 0, 6, 2, 4, 12, 11, 10, 9, 17, 16, 15, 14, 13},
          {7, 5, 8, 3, 6, 1, 4, 0, 2, 13, 12, 11, 10, 9, 17, 16, 15, 14},
          {8, 7, 6, 5, 4, 3, 2, 1, 0, 14, 13, 12, 11, 10, 9, 17, 16, 15},
          {6, 8, 4, 7, 2, 5, 0, 3, 1, 15, 14, 13, 12, 11, 10, 9, 17, 16},
          {4, 6, 2, 8, 0, 7, 1, 5, 3, 16, 15, 14, 13, 12, 11, 10, 9, 17},
          {2, 4, 0, 6, 1, 8, 3, 7, 5, 17, 16, 15, 14, 13, 12, 11, 10, 9}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (4/5 + 1/10 Exp[2 Pi I/9] + -1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|
            "copy" -> 3,
            "cos" -> (4/5 + -1/10 Exp[2 Pi I/9] + 1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 4/9]),
            "size" -> 2
          |>,
          <|"copy" -> 5, "cos" -> (7/10), "size" -> 2|>,
          <|
            "copy" -> 7,
            "cos" -> (4/5 + 1/10 Exp[2 Pi I 4/9] + 1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|"copy" -> 9, "cos" -> (-3/5), "size" -> 1|>,
          <|
            "copy" -> 10,
            "cos" -> (-4/5 + 1/10 Exp[2 Pi I/9] + -1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|
            "copy" -> 11,
            "cos" -> (-4/5 + -1/10 Exp[2 Pi I/9] + 1/10 Exp[2 Pi I 2/9] + -1/10 Exp[2 Pi I 4/9]),
            "size" -> 2
          |>,
          <|"copy" -> 12, "cos" -> (-9/10), "size" -> 2|>,
          <|
            "copy" -> 13,
            "cos" -> (-4/5 + 1/10 Exp[2 Pi I 4/9] + 1/10 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>
        },
        "rank" -> 10,
        "site_node" -> "n03",
        "subgroup_node" -> "n03",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 0, 2},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            2
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            2
          },
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 2},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 2},
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            2
          },
          {1, 0, -2},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), -2},
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), -2},
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            -2
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{3, 4}},
          {{3, 4}},
          {{1, 12}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{6, 2}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2},
          {3, 4, 5},
          {6, 7, 8},
          {9, 10, 11},
          {12, 13, 14},
          {15, 16, 17},
          {18, 19, 20},
          {21, 22, 23},
          {24, 25, 26},
          {27, 28, 29},
          {30, 31, 32},
          {33, 34, 35}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 9, 10, 11, 18, 19, 20, 27, 28, 29},
        "degree" -> 12,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {0, 1, 2},
            {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
            {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2}
          },
          "shape" -> "regular polygon",
          "vector" -> {0, 1, 2}
        |>,
        "hands" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9},
          {2, 0, 1, 5, 3, 4, 8, 6, 7, 11, 9, 10},
          {2, 0, 1, 5, 3, 4, 8, 6, 7, 11, 9, 10},
          {1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9},
          {2, 0, 1, 5, 3, 4, 8, 6, 7, 11, 9, 10},
          {3, 5, 4, 0, 2, 1, 9, 11, 10, 6, 8, 7},
          {4, 3, 5, 1, 0, 2, 10, 9, 11, 7, 6, 8},
          {5, 4, 3, 2, 1, 0, 11, 10, 9, 8, 7, 6},
          {3, 5, 4, 0, 2, 1, 9, 11, 10, 6, 8, 7},
          {4, 3, 5, 1, 0, 2, 10, 9, 11, 7, 6, 8},
          {5, 4, 3, 2, 1, 0, 11, 10, 9, 8, 7, 6},
          {3, 5, 4, 0, 2, 1, 9, 11, 10, 6, 8, 7},
          {4, 3, 5, 1, 0, 2, 10, 9, 11, 7, 6, 8},
          {5, 4, 3, 2, 1, 0, 11, 10, 9, 8, 7, 6},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 6, 10, 11, 9, 1, 2, 0, 4, 5, 3},
          {8, 6, 7, 11, 9, 10, 2, 0, 1, 5, 3, 4},
          {8, 6, 7, 11, 9, 10, 2, 0, 1, 5, 3, 4},
          {7, 8, 6, 10, 11, 9, 1, 2, 0, 4, 5, 3},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 6, 10, 11, 9, 1, 2, 0, 4, 5, 3},
          {8, 6, 7, 11, 9, 10, 2, 0, 1, 5, 3, 4},
          {9, 11, 10, 6, 8, 7, 3, 5, 4, 0, 2, 1},
          {10, 9, 11, 7, 6, 8, 4, 3, 5, 1, 0, 2},
          {11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0},
          {9, 11, 10, 6, 8, 7, 3, 5, 4, 0, 2, 1},
          {10, 9, 11, 7, 6, 8, 4, 3, 5, 1, 0, 2},
          {11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0},
          {9, 11, 10, 6, 8, 7, 3, 5, 4, 0, 2, 1},
          {10, 9, 11, 7, 6, 8, 4, 3, 5, 1, 0, 2},
          {11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 5, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 6, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 7, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 8, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 9, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 10, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 11, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 12,
        "site_node" -> "n00",
        "subgroup_node" -> "n04",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {0, -1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {0, 1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {0, -1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 9}},
          {{9, 1}},
          {{9, 1}},
          {{3, 3}},
          {{9, 1}},
          {{1, 1}, {2, 4}},
          {{1, 9}},
          {{9, 1}},
          {{9, 1}},
          {{3, 3}},
          {{9, 1}},
          {{1, 1}, {2, 4}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
        "degree" -> 9,
        "figure" -> <|"kind" -> "point", "orbit" -> 3, "vector" -> {1, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8},
          {1, 3, 0, 5, 2, 7, 4, 8, 6},
          {2, 0, 4, 1, 6, 3, 8, 5, 7},
          {3, 5, 1, 7, 0, 8, 2, 6, 4},
          {4, 2, 6, 0, 8, 1, 7, 3, 5},
          {5, 7, 3, 8, 1, 6, 0, 4, 2},
          {6, 4, 8, 2, 7, 0, 5, 1, 3},
          {7, 8, 5, 6, 3, 4, 1, 2, 0},
          {8, 6, 7, 4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 6, 5, 8, 7},
          {1, 0, 3, 2, 5, 4, 7, 6, 8},
          {3, 1, 5, 0, 7, 2, 8, 4, 6},
          {5, 3, 7, 1, 8, 0, 6, 2, 4},
          {7, 5, 8, 3, 6, 1, 4, 0, 2},
          {8, 7, 6, 5, 4, 3, 2, 1, 0},
          {6, 8, 4, 7, 2, 5, 0, 3, 1},
          {4, 6, 2, 8, 0, 7, 1, 5, 3},
          {2, 4, 0, 6, 1, 8, 3, 7, 5},
          {0, 1, 2, 3, 4, 5, 6, 7, 8},
          {1, 3, 0, 5, 2, 7, 4, 8, 6},
          {2, 0, 4, 1, 6, 3, 8, 5, 7},
          {3, 5, 1, 7, 0, 8, 2, 6, 4},
          {4, 2, 6, 0, 8, 1, 7, 3, 5},
          {5, 7, 3, 8, 1, 6, 0, 4, 2},
          {6, 4, 8, 2, 7, 0, 5, 1, 3},
          {7, 8, 5, 6, 3, 4, 1, 2, 0},
          {8, 6, 7, 4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 6, 5, 8, 7},
          {1, 0, 3, 2, 5, 4, 7, 6, 8},
          {3, 1, 5, 0, 7, 2, 8, 4, 6},
          {5, 3, 7, 1, 8, 0, 6, 2, 4},
          {7, 5, 8, 3, 6, 1, 4, 0, 2},
          {8, 7, 6, 5, 4, 3, 2, 1, 0},
          {6, 8, 4, 7, 2, 5, 0, 3, 1},
          {4, 6, 2, 8, 0, 7, 1, 5, 3},
          {2, 4, 0, 6, 1, 8, 3, 7, 5}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            "size" -> 2
          |>,
          <|
            "copy" -> 3,
            "cos" -> (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            "size" -> 2
          |>,
          <|"copy" -> 5, "cos" -> (-1/2), "size" -> 2|>,
          <|"copy" -> 7, "cos" -> (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]), "size" -> 2|>
        },
        "rank" -> 5,
        "site_node" -> "n05",
        "subgroup_node" -> "n05",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{2, 3}},
          {{6, 1}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23},
          {24, 25, 26, 27, 28, 29},
          {30, 31, 32, 33, 34, 35}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 18, 19, 20},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {0, 1, 2},
            {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
            {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
            {0, -1, -2},
            {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
            {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2}
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {0, 1, 2}
        |>,
        "hands" -> {{0, 1, 2}, {3, 4, 5}},
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {2, 0, 1, 5, 3, 4},
          {1, 2, 0, 4, 5, 3},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {5, 3, 4, 2, 0, 1},
          {4, 5, 3, 1, 2, 0},
          {3, 4, 5, 0, 1, 2},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 2|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 2|>
        },
        "rank" -> 4,
        "site_node" -> "n00",
        "subgroup_node" -> "n06",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {0, -1, -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {0, 1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {0, -1, 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
            2
          },
          {
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
            2
          },
          {
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
            2
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{2, 3}},
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}, {12, 13, 14}, {15, 16, 17}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 9, 10, 11},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 2, 0},
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              0
            },
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              0
            }
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {2, 0, 1, 5, 3, 4},
          {1, 2, 0, 4, 5, 3},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {2, 0, 1, 5, 3, 4},
          {1, 2, 0, 4, 5, 3},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 5, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 6,
        "site_node" -> "n02",
        "subgroup_node" -> "n07",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 0},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 8/36]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + Exp[2 Pi I 8/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (-1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {1, -2, 0},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + 1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 8/36] + -1/2 Exp[2 Pi I 10/36] + -1 Exp[2 Pi I 11/36]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 8/36] + Exp[2 Pi I 10/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 2/36] + 1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 8/36]),
            (-1/2 Exp[2 Pi I/36] + -1 Exp[2 Pi I 2/36] + -1 Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36] + Exp[2 Pi I 8/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I 2/36] + -1/2 Exp[2 Pi I 4/36] + -1 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 10/36] + Exp[2 Pi I 11/36]),
            (Exp[2 Pi I 2/36] + Exp[2 Pi I 4/36] + -1/2 Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 10/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{2, 3}},
          {{6, 1}},
          {{1, 2}, {2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}, {12, 13, 14}, {15, 16, 17}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 9, 10, 11},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 0, 2},
            {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 2},
            {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 2}
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 0, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {2, 0, 1, 5, 3, 4},
          {1, 2, 0, 4, 5, 3},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 5, 4, 0, 2, 1},
          {4, 3, 5, 1, 0, 2},
          {5, 4, 3, 2, 1, 0},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {5, 3, 4, 2, 0, 1},
          {4, 5, 3, 1, 2, 0},
          {3, 4, 5, 0, 1, 2},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3},
          {0, 2, 1, 3, 5, 4},
          {1, 0, 2, 4, 3, 5},
          {2, 1, 0, 5, 4, 3}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 2|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 2|>
        },
        "rank" -> 4,
        "site_node" -> "n03",
        "subgroup_node" -> "n08",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 0, 2},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 2},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 2},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            2
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            2
          },
          {1, 0, -2},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), -2},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), -2},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            -2
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            -2
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            -2
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{1, 4}},
          {{1, 4}},
          {{1, 4}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {1}, {0}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 9, 18, 27},
        "degree" -> 4,
        "figure" -> <|"kind" -> "spinning arrow", "vector" -> {0, 0, 1}|>,
        "hands" -> {{0, 1}, {2, 3}},
        "images" -> {
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> -1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 2, "cos" -> -1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 3, "cos" -> 1, "same_hand" -> False, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n13",
        "subgroup_node" -> "n09",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{1, 1}, {2, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{1, 1}, {2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2},
        "degree" -> 3,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 0, 0},
            {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
            {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0}
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 0, 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {2, 0, 1},
          {1, 2, 0},
          {0, 1, 2},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {2, 0, 1},
          {1, 2, 0},
          {0, 1, 2},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0},
          {0, 2, 1},
          {1, 0, 2},
          {2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 2|>
        },
        "rank" -> 2,
        "site_node" -> "n05",
        "subgroup_node" -> "n10",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
            0
          },
          {
            (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
            (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
            0
          },
          {
            (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
            (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {0, 1}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 18},
        "degree" -> 2,
        "figure" -> <|"kind" -> "helix", "vector" -> {0, 0, 1}|>,
        "hands" -> {{0}, {1}},
        "images" -> {
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> 1, "same_hand" -> False, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n13",
        "subgroup_node" -> "n11",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 9},
        "degree" -> 2,
        "figure" -> <|"kind" -> "spin", "vector" -> {0, 0, 1}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n13",
        "subgroup_node" -> "n12",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 9},
        "degree" -> 2,
        "figure" -> <|"kind" -> "point", "orbit" -> 4, "vector" -> {0, 0, 1}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n13",
        "subgroup_node" -> "n13",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}},
          {{1, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0},
        "degree" -> 1,
        "figure" -> <|"kind" -> "point", "orbit" -> 5, "vector" -> {0, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0},
          {0}
        },
        "pair_classes" -> {<|"copy" -> 0, "size" -> 1|>},
        "rank" -> 1,
        "site_node" -> "n14",
        "subgroup_node" -> "n14",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {{0, 0, 0}}
      |>
    },
    "marks" -> <|
      "columns" -> {"n00", "n01", "n02", "n03", "n04", "n05", "n06", "n07", "n08", "n09", "n10", "n11", "n12", "n13", "n14"},
      "rows" -> {
        {36, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {18, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {18, 0, 18, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {18, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {9, 1, 9, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 2, 0, 0, 6, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 6, 0, 6, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 0, 2, 6, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0},
        {3, 1, 3, 1, 3, 1, 1, 3, 1, 0, 1, 0, 0, 0, 0},
        {2, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0, 2, 0, 0, 0},
        {2, 0, 2, 0, 2, 0, 0, 2, 0, 2, 0, 0, 2, 0, 0},
        {2, 0, 0, 2, 2, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0},
        {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
      }
    |>
  |>,
  "schema" -> "point-group-atlas/group/1",
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 18,
      "residues" -> {
        <|"even" -> {0}, "irrep" -> "A_1'", "irrep_id" -> "A1p", "odd" -> {9}|>,
        <|"even" -> {0}, "irrep" -> "A_2'", "irrep_id" -> "A2p", "odd" -> {9}|>,
        <|"even" -> {8, 10}, "irrep" -> "E_1'", "irrep_id" -> "E1p", "odd" -> {1, 17}|>,
        <|"even" -> {2, 16}, "irrep" -> "E_2'", "irrep_id" -> "E2p", "odd" -> {7, 11}|>,
        <|"even" -> {6, 12}, "irrep" -> "E_3'", "irrep_id" -> "E3p", "odd" -> {3, 15}|>,
        <|"even" -> {4, 14}, "irrep" -> "E_4'", "irrep_id" -> "E4p", "odd" -> {5, 13}|>,
        <|"even" -> {9}, "irrep" -> "A_1''", "irrep_id" -> "A1pp", "odd" -> {0}|>,
        <|"even" -> {9}, "irrep" -> "A_2''", "irrep_id" -> "A2pp", "odd" -> {0}|>,
        <|"even" -> {1, 17}, "irrep" -> "E_1''", "irrep_id" -> "E1pp", "odd" -> {8, 10}|>,
        <|"even" -> {7, 11}, "irrep" -> "E_2''", "irrep_id" -> "E2pp", "odd" -> {2, 16}|>,
        <|"even" -> {3, 15}, "irrep" -> "E_3''", "irrep_id" -> "E3pp", "odd" -> {6, 12}|>,
        <|"even" -> {5, 13}, "irrep" -> "E_4''", "irrep_id" -> "E4pp", "odd" -> {4, 14}|>
      }
    |>,
    "closed_form" -> <|
      "abelian_index" -> 2,
      "abelian_part" -> "C_Nh",
      "cases" -> {
        <|
          "case" -> "chi_m != chi_-m, G abelian",
          "dim" -> 1,
          "kind" -> "single_ket",
          "vectors" -> "|J,m> for the first irrep of a complex pair, (-1)^m |J,m> for its partner (CONVENTIONS.md section 14.1)"
        |>,
        <|
          "case" -> "chi_m != chi_-m, G not abelian",
          "dim" -> 2,
          "kind" -> "partner_pair",
          "vectors" -> "mu = 1: |J,m_1>; mu = 2: c |J,-m_1>, c = +1 or -1, both times i when c != (-1)^m_1 (CONVENTIONS.md section 14.1)"
        |>,
        <|
          "case" -> "chi_m = chi_-m, m > 0",
          "dim" -> 1,
          "kind" -> "pm_pair",
          "vectors" -> "|J,m> + s |J,-m>, s = +1 and s = -1, times i when s != (-1)^m"
        |>,
        <|"case" -> "m = 0", "dim" -> 1, "kind" -> "single_ket", "vectors" -> "|J,0>"|>
      },
      "flip" -> "C_2x",
      "multiplicity" -> {
        <|
          "even" -> "floor(J/18) + 1",
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "odd" -> "floor((J+9)/18)"
        |>,
        <|
          "even" -> "floor(J/18)",
          "irrep" -> "A_2'",
          "irrep_id" -> "A2p",
          "odd" -> "floor((J+9)/18)"
        |>,
        <|"even" -> "n_18(J,8)", "irrep" -> "E_1'", "irrep_id" -> "E1p", "odd" -> "n_18(J,1)"|>,
        <|"even" -> "n_18(J,2)", "irrep" -> "E_2'", "irrep_id" -> "E2p", "odd" -> "n_18(J,7)"|>,
        <|"even" -> "n_18(J,6)", "irrep" -> "E_3'", "irrep_id" -> "E3p", "odd" -> "n_18(J,3)"|>,
        <|"even" -> "n_18(J,4)", "irrep" -> "E_4'", "irrep_id" -> "E4p", "odd" -> "n_18(J,5)"|>,
        <|
          "even" -> "floor((J+9)/18)",
          "irrep" -> "A_1''",
          "irrep_id" -> "A1pp",
          "odd" -> "floor(J/18)"
        |>,
        <|
          "even" -> "floor((J+9)/18)",
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "odd" -> "floor(J/18) + 1"
        |>,
        <|
          "even" -> "n_18(J,1)",
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "odd" -> "n_18(J,8)"
        |>,
        <|
          "even" -> "n_18(J,7)",
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "odd" -> "n_18(J,2)"
        |>,
        <|
          "even" -> "n_18(J,3)",
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "odd" -> "n_18(J,6)"
        |>,
        <|
          "even" -> "n_18(J,5)",
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "odd" -> "n_18(J,4)"
        |>
      },
      "parity_label_map" -> <|
        "A_1'" -> "A_1''",
        "A_1''" -> "A_1'",
        "A_2'" -> "A_2''",
        "A_2''" -> "A_2'",
        "E_1'" -> "E_1''",
        "E_1''" -> "E_1'",
        "E_2'" -> "E_2''",
        "E_2''" -> "E_2'",
        "E_3'" -> "E_3''",
        "E_3''" -> "E_3'",
        "E_4'" -> "E_4''",
        "E_4''" -> "E_4'"
      |>,
      "parity_rule" -> "D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)",
      "self_conjugacy_condition" -> "2m = 0 (mod N)",
      "structure_theorem" -> "A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m"
    |>,
    "enumerated" -> <|
      "J_max" -> 10,
      "J_min" -> 0,
      "block_count" -> 68,
      "blocks" -> {
        <|
          "J" -> 0,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 1,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 2,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 6,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -6|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 6,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -6|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 6,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -6|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 9,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 9|>, <|"e" -> -1, "m" -> -9|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_2'",
          "irrep_id" -> "A2p",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 9,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 9|>, <|"e" -> Exp[2 Pi I/4], "m" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 6,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -6|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_1'",
          "irrep_id" -> "A1p",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 10,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -10|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 10|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_3'",
          "irrep_id" -> "E3p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 6,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -6|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_4'",
          "irrep_id" -> "E4p",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_1''",
          "irrep_id" -> "A1pp",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 9,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 9|>, <|"e" -> Exp[2 Pi I/4], "m" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 9,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 9|>, <|"e" -> -1, "m" -> -9|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_4''",
          "irrep_id" -> "E4pp",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>
      },
      "vector_count" -> 121
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 9},
      "numerators" -> {
        <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "A_2'",
          "irrep_id" -> "A2p"
        |>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1'",
          "irrep_id" -> "E1p"
        |>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 1},
          "irrep" -> "E_2'",
          "irrep_id" -> "E2p"
        |>,
        <|"coefficients" -> {0, 0, 0, 1, 0, 0, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
        <|"coefficients" -> {0, 0, 0, 0, 1, 1}, "irrep" -> "E_4'", "irrep_id" -> "E4p"|>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "A_1''",
          "irrep_id" -> "A1pp"
        |>,
        <|"coefficients" -> {0, 1}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1''",
          "irrep_id" -> "E1pp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 1},
          "irrep" -> "E_2''",
          "irrep_id" -> "E2pp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 1},
          "irrep" -> "E_3''",
          "irrep_id" -> "E3pp"
        |>,
        <|"coefficients" -> {0, 0, 0, 0, 0, 1, 1}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
      }
    |>,
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 1,
    "count" -> 15,
    "embeddings" -> {
      <|
        "class_size" -> 1,
        "elements" -> {0},
        "id" -> "n00",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0},
          "setting" -> {}
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 36, "o3_class" -> "C1", "order" -> 1, "schoenflies" -> "C_1"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
      |>,
      <|
        "class_size" -> 9,
        "elements" -> {0, 9},
        "id" -> "n01",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 9},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 4,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 18, "o3_class" -> "C2", "order" -> 2, "schoenflies" -> "C_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 18},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 18},
          "setting" -> {
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 1,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 18, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
      |>,
      <|
        "class_size" -> 9,
        "elements" -> {0, 27},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 27},
          "setting" -> {
            <|
              "g_class" -> "sv",
              "g_index" -> 27,
              "g_symbol" -> "sigma_v",
              "h_index" -> 1,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 4,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 18, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 6},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 6},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 5,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C3", "order" -> 3, "schoenflies" -> "C_3"|>,
        "transversal" -> {0, 1, 2, 9, 10, 11, 18, 19, 20, 27, 28, 29}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 9, 27, 18},
            "setting" -> {
              <|
                "g_class" -> "C2",
                "g_index" -> 9,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "sv",
                "g_index" -> 27,
                "g_symbol" -> "sigma_v",
                "h_index" -> 2,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1p",
                "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2p",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1p",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2p",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3p",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E4p",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1pp",
                "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2pp",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1pp",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2pp",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3pp",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E4pp",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 9,
        "elements" -> {0, 9, 18, 27},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 9, 18, 27},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 4,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 9, "o3_class" -> "C2v", "order" -> 4, "schoenflies" -> "C_2v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 5, 6, 9, 12, 15},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 6, 9, 12, 15},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 5,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 12,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "D3", "order" -> 6, "schoenflies" -> "D_3"|>,
        "transversal" -> {0, 1, 2, 18, 19, 20}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 6, 18, 23, 24},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 6, 18, 23, 24},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 5,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 3,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "1E1p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "1E1p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "1E1p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C3h", "order" -> 6, "schoenflies" -> "C_3h"|>,
        "transversal" -> {0, 1, 2, 9, 10, 11}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 5, 6, 27, 30, 33},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 6, 27, 30, 33},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 5,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 27,
              "g_symbol" -> "sigma_v",
              "h_index" -> 3,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 12,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C3v", "order" -> 6, "schoenflies" -> "C_3v"|>,
        "transversal" -> {0, 1, 2, 9, 10, 11}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 3, 5, 7, 8, 6, 4, 2},
          "setting" -> {
            <|
              "g_class" -> "C9",
              "g_index" -> 1,
              "g_symbol" -> "C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "1E2", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "1E3", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "1E4", "multiplicity" -> 1|>,
              <|"irrep" -> "2E4", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "1E2", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "1E3", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "1E4", "multiplicity" -> 1|>,
              <|"irrep" -> "2E4", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C9", "order" -> 9, "schoenflies" -> "C_9"|>,
        "transversal" -> {0, 9, 18, 27}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 5,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 6,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 12,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "A1p", "multiplicity" -> 1|>,
              <|"irrep" -> "A2p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A2pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "A2pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "A1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "A2pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 3, "o3_class" -> "D3h", "order" -> 12, "schoenflies" -> "D_3h"|>,
        "transversal" -> {0, 1, 2}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 18,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          "setting" -> {
            <|
              "g_class" -> "C9",
              "g_index" -> 1,
              "g_symbol" -> "C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 9,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E4", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D9", "order" -> 18, "schoenflies" -> "D_9"|>,
        "transversal" -> {0, 18}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 3, 5, 7, 8, 6, 4, 2, 18, 19, 21, 23, 25, 26, 24, 22, 20},
          "setting" -> {
            <|
              "g_class" -> "C9",
              "g_index" -> 1,
              "g_symbol" -> "C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 9,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {
              <|"irrep" -> "1E1p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {
              <|"irrep" -> "1E2p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {
              <|"irrep" -> "1E3p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E4p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {
              <|"irrep" -> "1E4p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E4p", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {
              <|"irrep" -> "1E2pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {
              <|"irrep" -> "1E3pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3pp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E4pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {
              <|"irrep" -> "1E4pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E4pp", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C9h", "order" -> 18, "schoenflies" -> "C_9h"|>,
        "transversal" -> {0, 9}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 18,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "setting" -> {
            <|
              "g_class" -> "C9",
              "g_index" -> 1,
              "g_symbol" -> "C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 27,
              "g_symbol" -> "sigma_v",
              "h_index" -> 9,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E4", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C9v", "order" -> 18, "schoenflies" -> "C_9v"|>,
        "transversal" -> {0, 9}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 18,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "setting" -> {
            <|
              "g_class" -> "C9",
              "g_index" -> 1,
              "g_symbol" -> "C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 9,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 18,
              "g_symbol" -> "sigma_h",
              "h_index" -> 18,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 36,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1p",
            "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2p",
            "terms" -> {<|"irrep" -> "A2p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1p",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2p",
            "terms" -> {<|"irrep" -> "E2p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3p",
            "terms" -> {<|"irrep" -> "E3p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4p",
            "terms" -> {<|"irrep" -> "E4p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1pp",
            "terms" -> {<|"irrep" -> "A1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2pp",
            "terms" -> {<|"irrep" -> "A2pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1pp",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2pp",
            "terms" -> {<|"irrep" -> "E2pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3pp",
            "terms" -> {<|"irrep" -> "E3pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E4pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E4pp",
            "terms" -> {<|"irrep" -> "E4pp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 1, "o3_class" -> "D9h", "order" -> 36, "schoenflies" -> "D_9h"|>,
        "transversal" -> {0}
      |>
    },
    "embeddings_with_alternative_settings" -> 1
  |>,
  "subduction_o3" -> <|
    "J_max_tabulated" -> 20,
    "domain" -> "integer J",
    "embedding" -> <|"id" -> "D_9h/standard"|>,
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "A1p" -> 1,
          "A1pp" -> 1,
          "A2p" -> 1,
          "A2pp" -> 1,
          "E1p" -> 2,
          "E1pp" -> 2,
          "E2p" -> 2,
          "E2pp" -> 2,
          "E3p" -> 2,
          "E3pp" -> 2,
          "E4p" -> 2,
          "E4pp" -> 2
        |>,
        "residues" -> {
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>
        },
        "table" -> {
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 0,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 1,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 1,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 2,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 2,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 3,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 2,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 3,
            "E2p" -> 3,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "A1p" -> 1,
          "A1pp" -> 1,
          "A2p" -> 1,
          "A2pp" -> 1,
          "E1p" -> 2,
          "E1pp" -> 2,
          "E2p" -> 2,
          "E2pp" -> 2,
          "E3p" -> 2,
          "E3pp" -> 2,
          "E4p" -> 2,
          "E4pp" -> 2
        |>,
        "residues" -> {
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>
        },
        "table" -> {
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 0,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 0,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 0,
            "A2p" -> 0,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 0,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 0,
            "A1pp" -> 1,
            "A2p" -> 0,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 1,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 1,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 1,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 1,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 1
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 1,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 1,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 1,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 2,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 2,
            "E1p" -> 3,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          <|
            "A1p" -> 1,
            "A1pp" -> 2,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 3,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 3,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>
        }
      |>
    |>,
    "period" -> 18
  |>,
  "subduction_unitary" -> <|
    "levels" -> {
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E1p.json.gz",
        "chain" -> <|
          "image" -> "C_9v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_1'",
        "irrep_id" -> "E1p",
        "partner_functions" -> {"x-iy", "x+iy"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 9},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p"
              |>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 1},
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p"
              |>,
              <|"coefficients" -> {0, 0, 0, 1, 0, 0, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
              <|"coefficients" -> {0, 0, 0, 0, 1, 1}, "irrep" -> "E_4'", "irrep_id" -> "E4p"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_1''", "irrep_id" -> "A1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1''", "irrep_id" -> "E1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2''", "irrep_id" -> "E2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_3''", "irrep_id" -> "E3pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 2,
            "E1pp" -> 0,
            "E2p" -> 2,
            "E2pp" -> 0,
            "E3p" -> 2,
            "E3pp" -> 0,
            "E4p" -> 2,
            "E4pp" -> 0
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 2,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 2,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 2,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E2p.json.gz",
        "chain" -> <|
          "image" -> "C_9v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_2'",
        "irrep_id" -> "E2p",
        "partner_functions" -> {"(x-iy)^2", "(x+iy)^2"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 9},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|"coefficients" -> {0, 0, 0, 0, 1, 1}, "irrep" -> "E_1'", "irrep_id" -> "E1p"|>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p"
              |>,
              <|"coefficients" -> {0, 0, 0, 1, 0, 0, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 1},
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p"
              |>,
              <|"coefficients" -> {0}, "irrep" -> "A_1''", "irrep_id" -> "A1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1''", "irrep_id" -> "E1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2''", "irrep_id" -> "E2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_3''", "irrep_id" -> "E3pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 2,
            "E1pp" -> 0,
            "E2p" -> 2,
            "E2pp" -> 0,
            "E3p" -> 2,
            "E3pp" -> 0,
            "E4p" -> 2,
            "E4pp" -> 0
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 2,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 2,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 2,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E3p.json.gz",
        "chain" -> <|
          "image" -> "C_3v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_3'",
        "irrep_id" -> "E3p",
        "partner_functions" -> {"(x-iy)^3", "(x+iy)^3"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>, <|"e" -> 1, "quanta" -> {0, 3}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {3, 0}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {0, 3}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>, <|"e" -> 1, "quanta" -> {1, 4}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {4, 1}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {1, 4}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>, <|"e" -> 1, "quanta" -> {0, 6}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {6, 0}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {0, 6}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 3},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_2'", "irrep_id" -> "A2p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1'", "irrep_id" -> "E1p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2'", "irrep_id" -> "E2p"|>,
              <|"coefficients" -> {0, 1, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4'", "irrep_id" -> "E4p"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_1''", "irrep_id" -> "A1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1''", "irrep_id" -> "E1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2''", "irrep_id" -> "E2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_3''", "irrep_id" -> "E3pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 2,
            "E3pp" -> 0,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 3,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 3,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 2,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 3,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 4,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 2,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 4,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 3,
              "A1pp" -> 0,
              "A2p" -> 2,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 4,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E4p.json.gz",
        "chain" -> <|
          "image" -> "C_9v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_4'",
        "irrep_id" -> "E4p",
        "partner_functions" -> {"(x-iy)^4", "(x+iy)^4"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 9},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 1},
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p"
              |>,
              <|"coefficients" -> {0, 0, 0, 0, 1, 1}, "irrep" -> "E_2'", "irrep_id" -> "E2p"|>,
              <|"coefficients" -> {0, 0, 0, 1, 0, 0, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p"
              |>,
              <|"coefficients" -> {0}, "irrep" -> "A_1''", "irrep_id" -> "A1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1''", "irrep_id" -> "E1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2''", "irrep_id" -> "E2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_3''", "irrep_id" -> "E3pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 0,
            "A2p" -> 1,
            "A2pp" -> 0,
            "E1p" -> 2,
            "E1pp" -> 0,
            "E2p" -> 2,
            "E2pp" -> 0,
            "E3p" -> 2,
            "E3pp" -> 0,
            "E4p" -> 2,
            "E4pp" -> 0
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 2,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 2,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 2,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E1pp.json.gz",
        "chain" -> <|
          "image" -> "C_18v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_1''",
        "irrep_id" -> "E1pp",
        "partner_functions" -> {"(x-iy) z", "(x+iy) z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 18},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p"
              |>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_1''",
                "irrep_id" -> "A1pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2''",
                "irrep_id" -> "A2pp"
              |>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp"
              |>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 1,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 1
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 1,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 1,
                "A2p" -> 0,
                "A2pp" -> 1,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 1,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 2,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 2,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 2,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E2pp.json.gz",
        "chain" -> <|
          "image" -> "C_18v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_2''",
        "irrep_id" -> "E2pp",
        "partner_functions" -> {"(x-iy)^2 z", "(x+iy)^2 z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 18},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p"
              |>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_1''",
                "irrep_id" -> "A1pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2''",
                "irrep_id" -> "A2pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp"
              |>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp"
              |>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 1,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 1,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 1
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 1,
                "A2p" -> 0,
                "A2pp" -> 1,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 1
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 2,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 2
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 2,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E3pp.json.gz",
        "chain" -> <|
          "image" -> "C_6v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_3''",
        "irrep_id" -> "E3pp",
        "partner_functions" -> {"(x-iy)^3 z", "(x+iy)^3 z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1''",
                "irrep_id" -> "A1pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {3, 0}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {0, 3}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2''",
                "irrep_id" -> "A2pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>, <|"e" -> 1, "quanta" -> {0, 3}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1''",
                "irrep_id" -> "A1pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {4, 1}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {1, 4}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2''",
                "irrep_id" -> "A2pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>, <|"e" -> 1, "quanta" -> {1, 4}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>, <|"e" -> 1, "quanta" -> {0, 6}|>},
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "quanta" -> {6, 0}|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "quanta" -> {0, 6}|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 6},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|"coefficients" -> {0, 0, 0, 0, 0, 0, 1}, "irrep" -> "A_2'", "irrep_id" -> "A2p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1'", "irrep_id" -> "E1p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2'", "irrep_id" -> "E2p"|>,
              <|"coefficients" -> {0, 0, 1, 0, 1}, "irrep" -> "E_3'", "irrep_id" -> "E3p"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4'", "irrep_id" -> "E4p"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_1''", "irrep_id" -> "A1pp"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_2''", "irrep_id" -> "A2pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1''", "irrep_id" -> "E1pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2''", "irrep_id" -> "E2pp"|>,
              <|"coefficients" -> {0, 1, 0, 0, 0, 1}, "irrep" -> "E_3''", "irrep_id" -> "E3pp"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_4''", "irrep_id" -> "E4pp"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 1,
                "A2p" -> 0,
                "A2pp" -> 1,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 1,
                "A2p" -> 0,
                "A2pp" -> 1,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 1,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 0,
            "E1pp" -> 0,
            "E2p" -> 0,
            "E2pp" -> 0,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 0,
            "E4pp" -> 0
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 2,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 3,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 3,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 2,
              "A2p" -> 0,
              "A2pp" -> 2,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 3,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 2,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 4,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 2,
              "A2p" -> 0,
              "A2pp" -> 2,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 4,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 3,
              "A1pp" -> 0,
              "A2p" -> 2,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 4,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D9h/E4pp.json.gz",
        "chain" -> <|
          "image" -> "C_18v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_4''",
        "irrep_id" -> "E4pp",
        "partner_functions" -> {"(x-iy)^4 z", "(x+iy)^4 z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 2,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 3,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 4,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 3}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp",
                "kappa" -> 1,
                "l" -> 5,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 0}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 5}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp",
                "kappa" -> 1,
                "l" -> 3,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 1}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 4}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "l" -> 1,
                "v" -> 5,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {3, 2}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 3}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p",
                "kappa" -> 1,
                "l" -> 6,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {0, 6}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {6, 0}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p",
                "kappa" -> 1,
                "l" -> 4,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {1, 5}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {5, 1}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "l" -> 2,
                "v" -> 6,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "quanta" -> {2, 4}|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "quanta" -> {4, 2}|>}, "mu" -> 2|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 6,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {3, 3}|>}, "mu" -> 1|>}
              |>
            },
            "v_max" -> 6
          |>,
          "generating_function" -> <|
            "denominator" -> {2, 18},
            "numerators" -> {
              <|"coefficients" -> {1}, "irrep" -> "A_1'", "irrep_id" -> "A1p"|>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p"
              |>,
              <|
                "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_2'",
                "irrep_id" -> "E2p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3'",
                "irrep_id" -> "E3p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
                "irrep" -> "E_4'",
                "irrep_id" -> "E4p"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_1''",
                "irrep_id" -> "A1pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "A_2''",
                "irrep_id" -> "A2pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
                "irrep" -> "E_1''",
                "irrep_id" -> "E1pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_2''",
                "irrep_id" -> "E2pp"
              |>,
              <|
                "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_3''",
                "irrep_id" -> "E3pp"
              |>,
              <|
                "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp"
              |>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1p" -> 1,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 1
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 1,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 1,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 1,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 1,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 1,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 1,
                "A2p" -> 0,
                "A2pp" -> 1,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 1,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 1,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 0,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>,
              <|
                "A1p" -> 0,
                "A1pp" -> 0,
                "A2p" -> 0,
                "A2pp" -> 0,
                "E1p" -> 0,
                "E1pp" -> 0,
                "E2p" -> 0,
                "E2pp" -> 0,
                "E3p" -> 1,
                "E3pp" -> 0,
                "E4p" -> 0,
                "E4pp" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1p" -> 1,
            "A1pp" -> 1,
            "A2p" -> 1,
            "A2pp" -> 1,
            "E1p" -> 2,
            "E1pp" -> 2,
            "E2p" -> 2,
            "E2pp" -> 2,
            "E3p" -> 2,
            "E3pp" -> 2,
            "E4p" -> 2,
            "E4pp" -> 2
          |>,
          "period" -> 18,
          "table" -> {
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 1,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 1,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 1,
              "E3pp" -> 0,
              "E4p" -> 2,
              "E4pp" -> 0
            |>,
            <|
              "A1p" -> 0,
              "A1pp" -> 1,
              "A2p" -> 0,
              "A2pp" -> 1,
              "E1p" -> 0,
              "E1pp" -> 2,
              "E2p" -> 0,
              "E2pp" -> 1,
              "E3p" -> 0,
              "E3pp" -> 1,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 1,
              "E2pp" -> 0,
              "E3p" -> 2,
              "E3pp" -> 0,
              "E4p" -> 2,
              "E4pp" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{1, 1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{2, 1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 1,
            "partition" -> {1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"determinant" -> {{1, 1}, {2, -1}}, "e" -> 1|>,
                      <|"determinant" -> {{1, -1}, {2, 1}}, "e" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1'",
                "irrep_id" -> "E1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"determinant" -> {{2, 1}, {2, -1}}, "e" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"determinant" -> {{1, 1}, {1, -1}}, "e" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "dim" -> 3,
            "n" -> 2,
            "partition" -> {2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 1,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2'",
                "irrep_id" -> "A2p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}}, "e" -> Exp[2 Pi I/4]|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 2,
            "partition" -> {1, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 1,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_4''",
                "irrep_id" -> "E4pp",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "dim" -> 2,
            "n" -> 3,
            "partition" -> {2, 1},
            "table" -> <|
              "A1p" -> 0,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 1
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1'",
                "irrep_id" -> "A1p",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"determinant" -> {{1, 1}, {1, -1}, {2, 1}, {2, -1}}, "e" -> 1|>},
                    "mu" -> 1
                  |>
                }
              |>
            },
            "dim" -> 1,
            "n" -> 4,
            "partition" -> {2, 2},
            "table" -> <|
              "A1p" -> 1,
              "A1pp" -> 0,
              "A2p" -> 0,
              "A2pp" -> 0,
              "E1p" -> 0,
              "E1pp" -> 0,
              "E2p" -> 0,
              "E2pp" -> 0,
              "E3p" -> 0,
              "E3pp" -> 0,
              "E4p" -> 0,
              "E4pp" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>
    }
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "g_classes" -> 15,
      "g_classes_by_order" -> <|"1" -> 1, "12" -> 1, "18" -> 3, "2" -> 3, "3" -> 1, "36" -> 1, "4" -> 1, "6" -> 3, "9" -> 1|>,
      "o3_classes" -> 14,
      "o3_classes_by_order" -> <|"1" -> 1, "12" -> 1, "18" -> 3, "2" -> 2, "3" -> 1, "36" -> 1, "4" -> 1, "6" -> 3, "9" -> 1|>,
      "subgroups" -> 45
    |>,
    "edges" -> {
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n01",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 9}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n02",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 18}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n03",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 27}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n00",
        "upper" -> "n04",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 5, 6}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 9, 18, 27}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n01",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 18},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 9, 18, 27}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n02",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 18},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 5, 6, 18, 23, 24}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 27},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 9, 18, 27}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n03",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 27},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 5, 6, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 5, 6, 18, 23, 24}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 5, 6, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n04",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n05",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9, 18, 27},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_h", "sigma_v"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 9, 12, 15},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n06",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 9, 12, 15},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 18, 23, 24},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n07",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 18, 23, 24},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 27, 30, 33},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_v", "sigma_v", "sigma_v"},
          "upper_elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n08",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 27, 30, 33},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_v", "sigma_v", "sigma_v"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n09",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_9", "C_9^8", "C_9^2", "C_9^7", "C_3", "C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n09",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_9", "C_9^8", "C_9^2", "C_9^7", "C_3", "C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n09",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_9", "C_9^8", "C_9^2", "C_9^7", "C_3", "C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n10",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "C_3",
            "C_3^2",
            "C_2",
            "C_2",
            "C_2",
            "sigma_h",
            "S_3",
            "S_3^5",
            "sigma_v",
            "sigma_v",
            "sigma_v"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n11",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "C_9",
            "C_9^8",
            "C_9^2",
            "C_9^7",
            "C_3",
            "C_3^2",
            "C_9^4",
            "C_9^5",
            "C_2",
            "C_2",
            "C_2",
            "C_2",
            "C_2",
            "C_2",
            "C_2",
            "C_2",
            "C_2"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "C_9",
            "C_9^8",
            "C_9^2",
            "C_9^7",
            "C_3",
            "C_3^2",
            "C_9^4",
            "C_9^5",
            "sigma_h",
            "S_9",
            "S_9^17",
            "S_9^11",
            "S_9^7",
            "S_3",
            "S_3^5",
            "S_9^13",
            "S_9^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n13",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "C_9",
            "C_9^8",
            "C_9^2",
            "C_9^7",
            "C_3",
            "C_3^2",
            "C_9^4",
            "C_9^5",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_v"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>
    },
    "nodes" -> {
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0}|>},
          "representative" -> <|
            "class_ids" -> {"E"},
            "elements" -> {0},
            "poles" -> {<|"kind" -> "none"|>},
            "symbols" -> {"E"}
          |>
        |>,
        "id" -> "n00",
        "index" -> 36,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C1",
        "o3_schoenflies" -> "C_1",
        "order" -> 1
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "class_size" -> 9,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 9}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_9^5", "elements" -> {0, 10}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_9", "elements" -> {0, 11}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_3^2", "elements" -> {0, 12}|>,
            <|"conjugator" -> 3, "conjugator_symbol" -> "C_9^2", "elements" -> {0, 13}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_9^7", "elements" -> {0, 14}|>,
            <|"conjugator" -> 5, "conjugator_symbol" -> "C_3", "elements" -> {0, 15}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_9^8", "elements" -> {0, 16}|>,
            <|"conjugator" -> 7, "conjugator_symbol" -> "C_9^4", "elements" -> {0, 17}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E"},
            "elements" -> {0, 9},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
            "symbols" -> {"E", "C_2"}
          |>
        |>,
        "id" -> "n01",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "normalizer_order" -> 4,
        "o3_class" -> "C2",
        "o3_schoenflies" -> "C_2",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 18}|>},
          "representative" -> <|
            "class_ids" -> {"E", "sh"},
            "elements" -> {0, 18},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
            "symbols" -> {"E", "sigma_h"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 18,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "class_size" -> 9,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 27}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_9^5", "elements" -> {0, 28}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_9", "elements" -> {0, 29}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_3^2", "elements" -> {0, 30}|>,
            <|"conjugator" -> 3, "conjugator_symbol" -> "C_9^2", "elements" -> {0, 31}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_9^7", "elements" -> {0, 32}|>,
            <|"conjugator" -> 5, "conjugator_symbol" -> "C_3", "elements" -> {0, 33}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_9^8", "elements" -> {0, 34}|>,
            <|"conjugator" -> 7, "conjugator_symbol" -> "C_9^4", "elements" -> {0, 35}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "sv"},
            "elements" -> {0, 27},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
            "symbols" -> {"E", "sigma_v"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "normalizer_order" -> 4,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
          "node" -> "n12"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 6}|>},
          "representative" -> <|
            "class_ids" -> {"C3", "E"},
            "elements" -> {0, 5, 6},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_3", "C_3^2"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C3",
        "o3_schoenflies" -> "C_3",
        "order" -> 3
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "class_size" -> 9,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 9, 18, 27}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_9^5", "elements" -> {0, 10, 18, 28}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_9", "elements" -> {0, 11, 18, 29}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_3^2", "elements" -> {0, 12, 18, 30}|>,
            <|"conjugator" -> 3, "conjugator_symbol" -> "C_9^2", "elements" -> {0, 13, 18, 31}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_9^7", "elements" -> {0, 14, 18, 32}|>,
            <|"conjugator" -> 5, "conjugator_symbol" -> "C_3", "elements" -> {0, 15, 18, 33}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_9^8", "elements" -> {0, 16, 18, 34}|>,
            <|"conjugator" -> 7, "conjugator_symbol" -> "C_9^4", "elements" -> {0, 17, 18, 35}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "sh", "sv"},
            "elements" -> {0, 9, 18, 27},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "sigma_h", "sigma_v"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 9,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 9, 18, 27}, "node" -> "n05"|>,
        "normalizer_order" -> 4,
        "o3_class" -> "C2v",
        "o3_schoenflies" -> "C_2v",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 6, 9, 12, 15}|>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 5, 6, 10, 13, 16}
            |>,
            <|
              "conjugator" -> 1,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 5, 6, 11, 14, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "E"},
            "elements" -> {0, 5, 6, 9, 12, 15},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}, "node" -> "n10"|>,
        "normalizer_order" -> 12,
        "o3_class" -> "D3",
        "o3_schoenflies" -> "D_3",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
          "node" -> "n12"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 6, 18, 23, 24}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "elements" -> {0, 5, 6, 18, 23, 24},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C3h",
        "o3_schoenflies" -> "C_3h",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 6, 27, 30, 33}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 5, 6, 28, 31, 34}
            |>,
            <|
              "conjugator" -> 1,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 5, 6, 29, 32, 35}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "elements" -> {0, 5, 6, 27, 30, 33},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "sigma_v", "sigma_v", "sigma_v"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}, "node" -> "n10"|>,
        "normalizer_order" -> 12,
        "o3_class" -> "C3v",
        "o3_schoenflies" -> "C_3v",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
          "node" -> "n12"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_9", "C_9^8", "C_9^2", "C_9^7", "C_3", "C_3^2", "C_9^4", "C_9^5"}
          |>
        |>,
        "id" -> "n09",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C9",
        "o3_schoenflies" -> "C_9",
        "order" -> 9
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 5, 6, 10, 13, 16, 18, 23, 24, 28, 31, 34}
            |>,
            <|
              "conjugator" -> 1,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 5, 6, 11, 14, 17, 18, 23, 24, 29, 32, 35}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "E", "S3", "sh", "sv"},
            "elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "C_3",
              "C_3^2",
              "C_2",
              "C_2",
              "C_2",
              "sigma_h",
              "S_3",
              "S_3^5",
              "sigma_v",
              "sigma_v",
              "sigma_v"
            }
          |>
        |>,
        "id" -> "n10",
        "index" -> 3,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 9, 12, 15, 18, 23, 24, 27, 30, 33}, "node" -> "n10"|>,
        "normalizer_order" -> 12,
        "o3_class" -> "D3h",
        "o3_schoenflies" -> "D_3h",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>
            },
            "symbols" -> {
              "E",
              "C_9",
              "C_9^8",
              "C_9^2",
              "C_9^7",
              "C_3",
              "C_3^2",
              "C_9^4",
              "C_9^5",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2"
            }
          |>
        |>,
        "id" -> "n11",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "D9",
        "o3_schoenflies" -> "D_9",
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
          "node" -> "n12"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "S3", "S9", "S95", "S97", "sh"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 22, 23, 24, 25, 26},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "C_9",
              "C_9^8",
              "C_9^2",
              "C_9^7",
              "C_3",
              "C_3^2",
              "C_9^4",
              "C_9^5",
              "sigma_h",
              "S_9",
              "S_9^17",
              "S_9^11",
              "S_9^7",
              "S_3",
              "S_3^5",
              "S_9^13",
              "S_9^5"
            }
          |>
        |>,
        "id" -> "n12",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C9h",
        "o3_schoenflies" -> "C_9h",
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "sv"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "C_9",
              "C_9^8",
              "C_9^2",
              "C_9^7",
              "C_3",
              "C_3^2",
              "C_9^4",
              "C_9^5",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v"
            }
          |>
        |>,
        "id" -> "n13",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "C9v",
        "o3_schoenflies" -> "C_9v",
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 18}, "node" -> "n02"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E", "S3", "S9", "S95", "S97", "sh", "sv"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "C_9",
              "C_9^8",
              "C_9^2",
              "C_9^7",
              "C_3",
              "C_3^2",
              "C_9^4",
              "C_9^5",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "sigma_h",
              "S_9",
              "S_9^17",
              "S_9^11",
              "S_9^7",
              "S_3",
              "S_3^5",
              "S_9^13",
              "S_9^5",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_v"
            }
          |>
        |>,
        "id" -> "n14",
        "index" -> 1,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 36,
        "o3_class" -> "D9h",
        "o3_schoenflies" -> "D_9h",
        "order" -> 36
      |>
    }
  |>,
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 0, "1,3" -> 4, "2,1" -> 0, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 6, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "A1p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 0, "1,3" -> 4, "2,1" -> 0, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 6, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "A2p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 10, "2,1" -> 0, "2,2" -> 13, "3,1" -> 10|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 13, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 10, "2,1" -> 6, "2,2" -> 13, "3,1" -> 10|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 7, "2,1" -> 0, "2,2" -> 9, "3,1" -> 7|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 9, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 7, "2,1" -> 4, "2,2" -> 9, "3,1" -> 7|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E2p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 1, "1,3" -> 6, "2,1" -> 1, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 2, "2,1" -> 4, "2,2" -> 8, "3,1" -> 2|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E3p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 4, "1,3" -> 5, "2,1" -> 4, "2,2" -> 8, "3,1" -> 5|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E4p",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 0, "1,3" -> 4, "2,1" -> 0, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 6, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "A1pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 0, "1,3" -> 4, "2,1" -> 0, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 6, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "A2pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 10, "2,1" -> 0, "2,2" -> 13, "3,1" -> 10|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 13, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 10, "2,1" -> 6, "2,2" -> 13, "3,1" -> 10|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 7, "2,1" -> 0, "2,2" -> 9, "3,1" -> 7|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 9, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 7, "2,1" -> 4, "2,2" -> 9, "3,1" -> 7|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E2pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 1, "1,3" -> 6, "2,1" -> 1, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 2, "2,1" -> 4, "2,2" -> 8, "3,1" -> 2|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E3pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 4, "1,3" -> 5, "2,1" -> 4, "2,2" -> 8, "3,1" -> 5|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E4pp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 0, "1,3" -> 24, "2,1" -> 0, "2,2" -> 31, "3,1" -> 24|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 15, "2,2" -> 31, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 15, "1,3" -> 24, "2,1" -> 15, "2,2" -> 31, "3,1" -> 24|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {2, 3, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 3, 2}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {2, 0, 3, 0, 0, 0, 0, 1, 0, 3}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 19, "1,2" -> 0, "1,3" -> 53, "2,1" -> 0, "2,2" -> 66, "3,1" -> 53|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 33, "2,2" -> 66, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 19, "1,2" -> 33, "1,3" -> 53, "2,1" -> 33, "2,2" -> 66, "3,1" -> 53|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {3, 6, 7, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 7, 6, 3}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {3, 0, 7, 0, 3, 1, 0, 5, 0, 6}|>
      |>
    |>
  }
|>;
