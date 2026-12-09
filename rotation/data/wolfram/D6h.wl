(* D6h (D_6h): data/json/D6h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3t = <|
  "cartesian_tensors" -> <|
    "functions" -> {
      <|
        "J" -> 0,
        "irreps" -> {"A1g"},
        "kind" -> "polar",
        "name" -> "s",
        "poly" -> <|"0,0,0" -> 1|>,
        "set" -> "s",
        "single_irrep" -> True,
        "space" -> "polar-0"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1u"},
        "kind" -> "polar",
        "name" -> "p_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1u"},
        "kind" -> "polar",
        "name" -> "p_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"A2u"},
        "kind" -> "polar",
        "name" -> "p_z",
        "poly" -> <|"0,0,1" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"A1g"},
        "kind" -> "polar",
        "name" -> "d_z2",
        "poly" -> <|"0,0,2" -> 2, "0,2,0" -> -1, "2,0,0" -> -1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E2g"},
        "kind" -> "polar",
        "name" -> "d_x2-y2",
        "poly" -> <|"0,2,0" -> -1, "2,0,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E2g"},
        "kind" -> "polar",
        "name" -> "d_xy",
        "poly" -> <|"1,1,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E1g"},
        "kind" -> "polar",
        "name" -> "d_yz",
        "poly" -> <|"0,1,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"E1g"},
        "kind" -> "polar",
        "name" -> "d_zx",
        "poly" -> <|"1,0,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"A2u"},
        "kind" -> "polar",
        "name" -> "f_z3",
        "poly" -> <|"0,0,3" -> 2, "0,2,1" -> -3, "2,0,1" -> -3|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E1u"},
        "kind" -> "polar",
        "name" -> "f_xz2",
        "poly" -> <|"1,0,2" -> 4, "1,2,0" -> -1, "3,0,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E1u"},
        "kind" -> "polar",
        "name" -> "f_yz2",
        "poly" -> <|"0,1,2" -> 4, "0,3,0" -> -1, "2,1,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E2u"},
        "kind" -> "polar",
        "name" -> "f_z(x2-y2)",
        "poly" -> <|"0,2,1" -> -1, "2,0,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"E2u"},
        "kind" -> "polar",
        "name" -> "f_xyz",
        "poly" -> <|"1,1,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"B1u"},
        "kind" -> "polar",
        "name" -> "f_x(x2-3y2)",
        "poly" -> <|"1,2,0" -> -3, "3,0,0" -> 1|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"B2u"},
        "kind" -> "polar",
        "name" -> "f_y(3x2-y2)",
        "poly" -> <|"0,3,0" -> -1, "2,1,0" -> 3|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1g"},
        "kind" -> "axial",
        "name" -> "R_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> True,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"E1g"},
        "kind" -> "axial",
        "name" -> "R_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> True,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"A2g"},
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
            "irrep" -> "A1g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 1,
        "harmonic_dim" -> 1,
        "id" -> "polar-0",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 1|>,
        "rank" -> 0
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A2u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"1,0,0" -> 1|>, <|"0,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "polar-1",
        "kind" -> "polar",
        "multiplicities" -> <|"A2u" -> 1, "E1u" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,0,1" -> 1|>, <|"0,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "2,0,0" -> 1|>, <|"1,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "polar-2",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 2, "E1g" -> 1, "E2g" -> 1|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,2,0" -> -3, "3,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,3,0" -> -1, "2,1,0" -> 3|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "2,0,1" -> 1|>, <|"1,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "polar-3",
        "kind" -> "polar",
        "multiplicities" -> <|"A2u" -> 2, "B1u" -> 1, "B2u" -> 1, "E1u" -> 2, "E2u" -> 1|>,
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
            "irrep" -> "A1g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {<|"0,3,1" -> -1, "2,1,1" -> 3|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"1,2,1" -> -3, "3,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"0,4,0" -> -1, "4,0,0" -> 1|>,
              <|"3,1,0" -> 1|>,
              <|"0,4,0" -> -1, "2,2,0" -> 3|>,
              <|"0,2,2" -> -1, "2,0,2" -> 1|>,
              <|"1,3,0" -> 1|>,
              <|"1,1,2" -> 1|>
            },
            "dim" -> 6,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 3
          |>
        },
        "dim" -> 15,
        "harmonic_dim" -> 9,
        "id" -> "polar-4",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 3, "B1g" -> 1, "B2g" -> 1, "E1g" -> 2, "E2g" -> 3|>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A2g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"1,0,0" -> 1|>, <|"0,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "axial-1",
        "kind" -> "axial",
        "multiplicities" -> <|"A2g" -> 1, "E1g" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A1u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,0,1" -> 1|>, <|"0,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "2,0,0" -> 1|>, <|"1,1,0" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "axial-2",
        "kind" -> "axial",
        "multiplicities" -> <|"A1u" -> 2, "E1u" -> 1, "E2u" -> 1|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1,2,0" -> -3, "3,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,3,0" -> -1, "2,1,0" -> 3|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "2,0,1" -> 1|>, <|"1,1,1" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "axial-3",
        "kind" -> "axial",
        "multiplicities" -> <|"A2g" -> 2, "B1g" -> 1, "B2g" -> 1, "E1g" -> 2, "E2g" -> 1|>,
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
            "irrep" -> "A1g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {<|"14" -> 1, "24" -> -1, "56" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"15" -> 1, "25" -> -1, "46" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> -1|>,
              <|"12" -> 1, "22" -> -2, "66" -> 1|>,
              <|"13" -> 1, "23" -> -1|>,
              <|"16" -> 1|>,
              <|"26" -> 1|>,
              <|"36" -> 1|>,
              <|"44" -> 1, "55" -> -1|>,
              <|"45" -> 1|>
            },
            "dim" -> 8,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 4
          |>
        },
        "dim" -> 21,
        "id" -> "elastic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 5, "B1g" -> 1, "B2g" -> 1, "E1g" -> 3, "E2g" -> 4|>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"14" -> 1, "25" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"15" -> 1, "24" -> 1|>, <|"31" -> 1, "32" -> 1|>, <|"33" -> 1|>},
            "dim" -> 3,
            "field" -> "Q",
            "irrep" -> "A2u",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {<|"11" -> 1, "12" -> -1, "26" -> -2|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"16" -> 2, "21" -> 1, "22" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2u",
            "multiplicity" -> 1
          |>,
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
            "irrep" -> "E1u",
            "multiplicity" -> 4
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
            "irrep" -> "E2u",
            "multiplicity" -> 2
          |>
        },
        "dim" -> 18,
        "id" -> "piezoelectric",
        "kind" -> "polar",
        "multiplicities" -> <|"A1u" -> 1, "A2u" -> 3, "B1u" -> 1, "B2u" -> 1, "E1u" -> 4, "E2u" -> 2|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"41" -> 1, "52" -> -1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "A1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"13" -> 1, "23" -> 1|>, <|"33" -> 1|>, <|"42" -> 1, "51" -> 1|>},
            "dim" -> 3,
            "field" -> "Q",
            "irrep" -> "A2g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {<|"11" -> 1, "21" -> -1, "62" -> -2|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"12" -> 1, "22" -> -1, "61" -> 2|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "B2g",
            "multiplicity" -> 1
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
            "irrep" -> "E1g",
            "multiplicity" -> 4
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
            "irrep" -> "E2g",
            "multiplicity" -> 2
          |>
        },
        "dim" -> 18,
        "id" -> "electrogyration",
        "kind" -> "axial",
        "multiplicities" -> <|"A1g" -> 1, "A2g" -> 3, "B1g" -> 1, "B2g" -> 1, "E1g" -> 4, "E2g" -> 2|>,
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
            "irrep" -> "A1g",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {<|"16" -> 1, "26" -> -1, "61" -> -1, "62" -> 1|>, <|"45" -> 1, "54" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"14" -> 1, "24" -> -1, "65" -> 1|>, <|"41" -> 1, "42" -> -1, "56" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"15" -> 1, "25" -> -1, "64" -> -1|>, <|"46" -> 1, "51" -> -1, "52" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "B2g",
            "multiplicity" -> 2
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
            "irrep" -> "E1g",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> -1|>,
              <|"12" -> 2, "22" -> -2, "66" -> 1|>,
              <|"13" -> 1, "23" -> -1|>,
              <|"16" -> 1, "62" -> -1|>,
              <|"21" -> 2, "22" -> -2, "66" -> 1|>,
              <|"26" -> 1, "62" -> 1|>,
              <|"31" -> 1, "32" -> -1|>,
              <|"36" -> 1|>,
              <|"44" -> 1, "55" -> -1|>,
              <|"45" -> 1, "54" -> 1|>,
              <|"61" -> 1, "62" -> 1|>,
              <|"63" -> 1|>
            },
            "dim" -> 12,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 6
          |>
        },
        "dim" -> 36,
        "id" -> "photoelastic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 6, "A2g" -> 2, "B1g" -> 2, "B2g" -> 2, "E1g" -> 6, "E2g" -> 6|>,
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
            "irrep" -> "A1g",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"1112" -> 1, "1222" -> 3, "2111" -> -3, "2122" -> -1|>,
              <|"1233" -> 1, "2133" -> -1|>
            },
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "A2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1123" -> 1, "2113" -> 1, "2223" -> -1|>, <|"3112" -> 1, "3222" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "B1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"1113" -> 1, "1223" -> -1, "2123" -> -1|>, <|"3111" -> 1, "3122" -> -1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "B2g",
            "multiplicity" -> 2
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
            "irrep" -> "E1g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"1111" -> 1, "2222" -> -1|>,
              <|"1112" -> 1, "2122" -> 1|>,
              <|"1122" -> 1, "2222" -> -1|>,
              <|"1133" -> 1, "2233" -> -1|>,
              <|"1222" -> 1, "2122" -> 1|>,
              <|"1233" -> 1, "2133" -> 1|>,
              <|"2111" -> 1, "2122" -> -1|>,
              <|"2112" -> 1, "2222" -> -1|>,
              <|"3113" -> 1, "3223" -> -1|>,
              <|"3123" -> 1|>
            },
            "dim" -> 10,
            "field" -> "Q",
            "irrep" -> "E2g",
            "multiplicity" -> 5
          |>
        },
        "dim" -> 30,
        "id" -> "third-harmonic",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 4, "A2g" -> 2, "B1g" -> 2, "B2g" -> 2, "E1g" -> 5, "E2g" -> 5|>,
        "rank" -> 4
      |>,
      <|
        "dim" -> 81,
        "id" -> "general-4",
        "kind" -> "polar",
        "multiplicities" -> <|"A1g" -> 10, "A2g" -> 9, "B1g" -> 4, "B2g" -> 4, "E1g" -> 16, "E2g" -> 11|>,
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
        "centralizer_order" -> 24,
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
        "angle" -> {1, 6},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 12,
        "det" -> 1,
        "display" -> "2C_{6}",
        "element_order" -> 6,
        "id" -> "C6",
        "inverse_class" -> "C6",
        "label" -> "2C_6",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "C2"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 3},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 12,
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
        "angle" -> {1, 2},
        "axis_order_n" -> 2,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{2}",
        "element_order" -> 2,
        "id" -> "C2",
        "inverse_class" -> "C2",
        "label" -> "C_2",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "C2"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 2},
        "axis_order_n" -> 2,
        "axis_type" -> "perpendicular",
        "centralizer_order" -> 8,
        "det" -> 1,
        "display" -> "3C_{2}'",
        "element_order" -> 2,
        "id" -> "C2p",
        "inverse_class" -> "C2p",
        "label" -> "3C_2'",
        "pole" -> <|"azimuth_turn" -> {0, 1}, "kind" -> "axis"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "C2p"|>,
        "size" -> 3
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 2},
        "axis_order_n" -> 2,
        "axis_type" -> "perpendicular",
        "centralizer_order" -> 8,
        "det" -> 1,
        "display" -> "3C_{2}''",
        "element_order" -> 2,
        "id" -> "C2pp",
        "inverse_class" -> "C2pp",
        "label" -> "3C_2''",
        "pole" -> <|"azimuth_turn" -> {1, 12}, "kind" -> "axis"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "C2pp"|>,
        "size" -> 3
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 2},
        "axis_order_n" -> 1,
        "axis_type" -> "inversion",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "i",
        "element_order" -> 2,
        "id" -> "i",
        "inverse_class" -> "i",
        "label" -> "i",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "i"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {0, 1},
        "axis_order_n" -> 2,
        "axis_type" -> "horizontal-mirror",
        "centralizer_order" -> 24,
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
        "angle" -> {1, 6},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 12,
        "det" -> -1,
        "display" -> "2S_{6}",
        "element_order" -> 6,
        "id" -> "S6",
        "inverse_class" -> "S6",
        "label" -> "2S_6",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "i"|>,
        "size" -> 2
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {1, 3},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 12,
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
        "angle" -> {0, 1},
        "axis_order_n" -> 2,
        "axis_type" -> "vertical-mirror",
        "centralizer_order" -> 8,
        "det" -> -1,
        "display" -> "3\\sigma_{v}",
        "element_order" -> 2,
        "id" -> "sv",
        "inverse_class" -> "sv",
        "label" -> "3sigma_v",
        "pole" -> <|"azimuth_turn" -> {0, 1}, "kind" -> "plane_normal_in_xy"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "sv"|>,
        "size" -> 3
      |>,
      <|
        "ambivalent" -> True,
        "angle" -> {0, 1},
        "axis_order_n" -> 2,
        "axis_type" -> "vertical-mirror",
        "centralizer_order" -> 8,
        "det" -> -1,
        "display" -> "3\\sigma_{d}",
        "element_order" -> 2,
        "id" -> "sd",
        "inverse_class" -> "sd",
        "label" -> "3sigma_d",
        "pole" -> <|"azimuth_turn" -> {1, 12}, "kind" -> "plane_normal_in_xy"|>,
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "sd"|>,
        "size" -> 3
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> "Gamma_1^+",
        "bilbao" -> "Gamma_1^+",
        "chi" -> {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{1g}",
        "frobenius_schur" -> 1,
        "id" -> "A1g",
        "image" -> "C_1",
        "kernel" -> "n31",
        "label" -> "A_1g",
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
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_1g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_2^+",
        "bilbao" -> "Gamma_2^+",
        "chi" -> {1, 1, 1, 1, -1, -1, 1, 1, 1, 1, -1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{2g}",
        "frobenius_schur" -> 1,
        "id" -> "A2g",
        "image" -> "C_2",
        "kernel" -> "n25",
        "label" -> "A_2g",
        "matrices" -> <|
          "by_element" -> {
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
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "A_2g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_4^+",
        "bilbao" -> "Gamma_3^+",
        "chi" -> {1, -1, 1, -1, 1, -1, 1, -1, 1, -1, -1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_{1g}",
        "frobenius_schur" -> 1,
        "id" -> "B1g",
        "image" -> "C_2",
        "kernel" -> "n27",
        "label" -> "B_1g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_1g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_3^+",
        "bilbao" -> "Gamma_4^+",
        "chi" -> {1, -1, 1, -1, -1, 1, 1, -1, 1, -1, 1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_{2g}",
        "frobenius_schur" -> 1,
        "id" -> "B2g",
        "image" -> "C_2",
        "kernel" -> "n29",
        "label" -> "B_2g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_2g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_5^+",
        "bilbao" -> "Gamma_6^+",
        "chi" -> {2, 1, -1, -2, 0, 0, 2, -2, -1, 1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1g}",
        "frobenius_schur" -> 1,
        "id" -> "E1g",
        "image" -> "C_6v",
        "kernel" -> "n04",
        "label" -> "E_1g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1, 0}, {0, -1}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}}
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
        "mulliken" -> "E_1g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_6^+",
        "bilbao" -> "Gamma_5^+",
        "chi" -> {2, -1, -1, 2, 0, 0, 2, 2, -1, -1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{2g}",
        "frobenius_schur" -> 1,
        "id" -> "E2g",
        "image" -> "C_3v",
        "kernel" -> "n10",
        "label" -> "E_2g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{1, 0}, {0, 1}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}}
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
        "mulliken" -> "E_2g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_1^-",
        "bilbao" -> "Gamma_1^-",
        "chi" -> {1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{1u}",
        "frobenius_schur" -> 1,
        "id" -> "A1u",
        "image" -> "C_2",
        "kernel" -> "n24",
        "label" -> "A_1u",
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
        "mulliken" -> "A_1u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_2^-",
        "bilbao" -> "Gamma_2^-",
        "chi" -> {1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_{2u}",
        "frobenius_schur" -> 1,
        "id" -> "A2u",
        "image" -> "C_2",
        "kernel" -> "n26",
        "label" -> "A_2u",
        "matrices" -> <|
          "by_element" -> {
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
        "mulliken" -> "A_2u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_4^-",
        "bilbao" -> "Gamma_3^-",
        "chi" -> {1, -1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_{1u}",
        "frobenius_schur" -> 1,
        "id" -> "B1u",
        "image" -> "C_2",
        "kernel" -> "n28",
        "label" -> "B_1u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_1u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_3^-",
        "bilbao" -> "Gamma_4^-",
        "chi" -> {1, -1, 1, -1, -1, 1, -1, 1, -1, 1, -1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_{2u}",
        "frobenius_schur" -> 1,
        "id" -> "B2u",
        "image" -> "C_2",
        "kernel" -> "n30",
        "label" -> "B_2u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_2u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_5^-",
        "bilbao" -> "Gamma_6^-",
        "chi" -> {2, 1, -1, -2, 0, 0, -2, 2, 1, -1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1u}",
        "frobenius_schur" -> 1,
        "id" -> "E1u",
        "image" -> "C_6v",
        "kernel" -> "n05",
        "label" -> "E_1u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1, 0}, {0, -1}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{0, 1}, {1, 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}}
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
        "mulliken" -> "E_1u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> "Gamma_6^-",
        "bilbao" -> "Gamma_5^-",
        "chi" -> {2, -1, -1, 2, 0, 0, -2, -2, 1, 1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{2u}",
        "frobenius_schur" -> 1,
        "id" -> "E2u",
        "image" -> "C_6v",
        "kernel" -> "n01",
        "label" -> "E_2u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{1, 0}, {0, 1}},
            {{0, -1}, {-1, 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1}, {-1, 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{-1, 0}, {0, -1}},
            {{-1, 0}, {0, -1}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, 1}, {1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}}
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
        "mulliken" -> "E_2u",
        "pair_label" -> Null
      |>
    }
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {"A1g", "A2g", "B1g", "B2g", "E1g", "E2g", "A1u", "A2u", "B1u", "B2u", "E1u", "E2u"},
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1g",
        "b" -> "A1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "A2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "A1g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "A1g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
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
        "a" -> "A1g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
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
        "a" -> "A2g",
        "b" -> "A2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "A2g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "A2g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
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
        "a" -> "A2g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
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
        "a" -> "B1g",
        "b" -> "B1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "B2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1g",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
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
        "a" -> "E1g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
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
        "a" -> "E1g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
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
        "a" -> "E1g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1u",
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
            "c" -> "A2u",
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
            "c" -> "E2u",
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
        "a" -> "E1g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E2g",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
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
        "a" -> "E2g",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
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
        "a" -> "E2g",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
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
        "a" -> "E2g",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1u",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "B2u",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1u",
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
            "c" -> "A2u",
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
            "c" -> "E2u",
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
        "a" -> "A1u",
        "b" -> "A1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "A1u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "A2u",
        "b" -> "A2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "A2u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "B1u",
        "b" -> "B1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1u",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1u",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B1u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2u",
        "b" -> "B2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2u",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "B2u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E1u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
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
        "a" -> "E1u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1g",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "B2g",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E2u",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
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
    "count" -> 24,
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
        "angle" -> {1, 6},
        "class_id" -> "C6",
        "class_label" -> "2C_6",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 1,
        "inverse" -> 2,
        "matrix" -> {
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_6^+",
          "root" -> "C_6",
          "sense" -> "+"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_6"
      |>,
      <|
        "angle" -> {5, 6},
        "class_id" -> "C6",
        "class_label" -> "2C_6",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 2,
        "inverse" -> 1,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_6^-",
          "root" -> "C_6",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_6^5"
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
        "index" -> 3,
        "inverse" -> 4,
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
        "index" -> 4,
        "inverse" -> 3,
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
        "angle" -> {1, 2},
        "class_id" -> "C2",
        "class_label" -> "C_2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 2}|>
        |>,
        "index" -> 5,
        "inverse" -> 5,
        "matrix" -> {{-1, 0, 0}, {0, -1, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_2",
          "root" -> "C_2",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2p",
        "class_label" -> "3C_2'",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 2}|>
        |>,
        "index" -> 6,
        "inverse" -> 6,
        "matrix" -> {{1, 0, 0}, {0, -1, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 1,
          "name" -> "C_2'(1)",
          "root" -> "C_2'",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2p",
        "class_label" -> "3C_2'",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 7,
        "inverse" -> 7,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 2,
          "name" -> "C_2'(2)",
          "root" -> "C_2'",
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
        "class_id" -> "C2p",
        "class_label" -> "3C_2'",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 8,
        "inverse" -> 8,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 3,
          "name" -> "C_2'(3)",
          "root" -> "C_2'",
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
        "class_id" -> "C2pp",
        "class_label" -> "3C_2''",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 9,
        "inverse" -> 9,
        "matrix" -> {
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 1,
          "name" -> "C_2''(1)",
          "root" -> "C_2''",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2pp",
        "class_label" -> "3C_2''",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {0, 1}|>
        |>,
        "index" -> 10,
        "inverse" -> 10,
        "matrix" -> {{-1, 0, 0}, {0, 1, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 2,
          "name" -> "C_2''(2)",
          "root" -> "C_2''",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "C2pp",
        "class_label" -> "3C_2''",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 11,
        "inverse" -> 11,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 3,
          "name" -> "C_2''(3)",
          "root" -> "C_2''",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          "kind" -> "axis"
        |>,
        "symbol" -> "C_2"
      |>,
      <|
        "angle" -> {1, 2},
        "class_id" -> "i",
        "class_label" -> "i",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {0, 1}|>
        |>,
        "index" -> 12,
        "inverse" -> 12,
        "matrix" -> {{-1, 0, 0}, {0, -1, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 0,
          "axis_index" -> Null,
          "name" -> "i",
          "root" -> "i",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"kind" -> "none"|>,
        "symbol" -> "i"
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
        "index" -> 13,
        "inverse" -> 13,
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
        "angle" -> {1, 6},
        "class_id" -> "S6",
        "class_label" -> "2S_6",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 14,
        "inverse" -> 15,
        "matrix" -> {
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_6^+",
          "root" -> "S_6",
          "sense" -> "+"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_6"
      |>,
      <|
        "angle" -> {5, 6},
        "class_id" -> "S6",
        "class_label" -> "2S_6",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 15,
        "inverse" -> 14,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_6^-",
          "root" -> "S_6",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_6^5"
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
        "index" -> 16,
        "inverse" -> 17,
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
        "index" -> 17,
        "inverse" -> 16,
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
        "angle" -> {0, 1},
        "class_id" -> "sv",
        "class_label" -> "3sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {0, 1}|>
        |>,
        "index" -> 18,
        "inverse" -> 18,
        "matrix" -> {{1, 0, 0}, {0, -1, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 3,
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
        "class_label" -> "3sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 19,
        "inverse" -> 19,
        "matrix" -> {
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 2,
          "name" -> "sigma_v(2)",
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
        "class_label" -> "3sigma_v",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 20,
        "inverse" -> 20,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 3,
          "name" -> "sigma_v(3)",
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
        "class_id" -> "sd",
        "class_label" -> "3sigma_d",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 21,
        "inverse" -> 21,
        "matrix" -> {
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 1,
          "name" -> "sigma_d(1)",
          "root" -> "sigma_d",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_d"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sd",
        "class_label" -> "3sigma_d",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {1, 2}|>
        |>,
        "index" -> 22,
        "inverse" -> 22,
        "matrix" -> {{-1, 0, 0}, {0, 1, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 2,
          "name" -> "sigma_d(2)",
          "root" -> "sigma_d",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
        "symbol" -> "sigma_d"
      |>,
      <|
        "angle" -> {0, 1},
        "class_id" -> "sd",
        "class_label" -> "3sigma_d",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {1, 2}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 23,
        "inverse" -> 23,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 3,
          "axis_index" -> 3,
          "name" -> "sigma_d(3)",
          "root" -> "sigma_d",
          "sense" -> Null
        |>,
        "order" -> 2,
        "pole" -> <|
          "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          "kind" -> "plane_normal"
        |>,
        "symbol" -> "sigma_d"
      |>
    },
    "multiplication_table" -> {
      {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
      {1, 3, 0, 5, 2, 4, 11, 9, 10, 6, 7, 8, 17, 14, 16, 13, 12, 15, 23, 21, 22, 18, 19, 20},
      {2, 0, 4, 1, 5, 3, 9, 10, 11, 7, 8, 6, 16, 15, 13, 17, 14, 12, 21, 22, 23, 19, 20, 18},
      {3, 5, 1, 4, 0, 2, 8, 6, 7, 11, 9, 10, 15, 16, 12, 14, 17, 13, 20, 18, 19, 23, 21, 22},
      {4, 2, 5, 0, 3, 1, 7, 8, 6, 10, 11, 9, 14, 17, 15, 12, 13, 16, 19, 20, 18, 22, 23, 21},
      {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7, 13, 12, 17, 16, 15, 14, 22, 23, 21, 20, 18, 19},
      {6, 9, 11, 7, 8, 10, 0, 3, 4, 1, 5, 2, 22, 18, 21, 23, 19, 20, 13, 16, 17, 14, 12, 15},
      {7, 10, 9, 8, 6, 11, 4, 0, 3, 2, 1, 5, 23, 19, 22, 21, 20, 18, 17, 13, 16, 15, 14, 12},
      {8, 11, 10, 6, 7, 9, 3, 4, 0, 5, 2, 1, 21, 20, 23, 22, 18, 19, 16, 17, 13, 12, 15, 14},
      {9, 7, 6, 10, 11, 8, 2, 1, 5, 0, 3, 4, 20, 21, 19, 18, 22, 23, 15, 14, 12, 13, 16, 17},
      {10, 8, 7, 11, 9, 6, 5, 2, 1, 4, 0, 3, 18, 22, 20, 19, 23, 21, 12, 15, 14, 17, 13, 16},
      {11, 6, 8, 9, 10, 7, 1, 5, 2, 3, 4, 0, 19, 23, 18, 20, 21, 22, 14, 12, 15, 16, 17, 13},
      {12, 17, 16, 15, 14, 13, 22, 23, 21, 20, 18, 19, 0, 5, 4, 3, 2, 1, 10, 11, 9, 8, 6, 7},
      {13, 14, 15, 16, 17, 12, 18, 19, 20, 21, 22, 23, 5, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11},
      {14, 16, 13, 12, 15, 17, 23, 21, 22, 18, 19, 20, 4, 1, 3, 0, 5, 2, 11, 9, 10, 6, 7, 8},
      {15, 13, 17, 14, 12, 16, 21, 22, 23, 19, 20, 18, 3, 2, 0, 4, 1, 5, 9, 10, 11, 7, 8, 6},
      {16, 12, 14, 17, 13, 15, 20, 18, 19, 23, 21, 22, 2, 3, 5, 1, 4, 0, 8, 6, 7, 11, 9, 10},
      {17, 15, 12, 13, 16, 14, 19, 20, 18, 22, 23, 21, 1, 4, 2, 5, 0, 3, 7, 8, 6, 10, 11, 9},
      {18, 21, 23, 19, 20, 22, 13, 16, 17, 14, 12, 15, 10, 6, 9, 11, 7, 8, 0, 3, 4, 1, 5, 2},
      {19, 22, 21, 20, 18, 23, 17, 13, 16, 15, 14, 12, 11, 7, 10, 9, 8, 6, 4, 0, 3, 2, 1, 5},
      {20, 23, 22, 18, 19, 21, 16, 17, 13, 12, 15, 14, 9, 8, 11, 10, 6, 7, 3, 4, 0, 5, 2, 1},
      {21, 19, 18, 22, 23, 20, 15, 14, 12, 13, 16, 17, 8, 9, 7, 6, 10, 11, 2, 1, 5, 0, 3, 4},
      {22, 20, 19, 23, 21, 18, 12, 15, 14, 17, 13, 16, 6, 10, 8, 7, 11, 9, 5, 2, 1, 4, 0, 3},
      {23, 18, 20, 21, 22, 19, 14, 12, 15, 16, 17, 13, 7, 11, 6, 8, 9, 10, 1, 5, 2, 3, 4, 0}
    }
  |>,
  "fundamental_domain" -> <|
    "cell" -> <|
      "facets" -> {
        <|
          "angle" -> {1, 6},
          "distance" -> (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          "element" -> 1,
          "inverse" -> 2,
          "unit_axis" -> {0, 0, 1}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 6,
          "inverse" -> 6,
          "unit_axis" -> {1, 0, 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 7,
          "inverse" -> 7,
          "unit_axis" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 8,
          "inverse" -> 8,
          "unit_axis" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 9,
          "inverse" -> 9,
          "unit_axis" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 10,
          "inverse" -> 10,
          "unit_axis" -> {0, 1, 0}
        |>,
        <|
          "angle" -> {1, 2},
          "distance" -> 1,
          "element" -> 11,
          "inverse" -> 11,
          "unit_axis" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0}
        |>
      },
      "shape" -> "prism",
      "vertices" -> {
        {
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          -1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          -1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        {
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          -1,
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          -1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (-1 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (1 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        {
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1,
          (-2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        }
      }
    |>,
    "components" -> {"proper"},
    "harmonics" -> <|
      "blocks" -> "rotation/D6h#/subduction_basis",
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
        <|"J" -> 6, "harmonics" -> 26, "invariants" -> 2, "p" -> 1|>,
        <|"J" -> 6, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 7, "harmonics" -> 15, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 7, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 8, "harmonics" -> 34, "invariants" -> 2, "p" -> 1|>,
        <|"J" -> 8, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 9, "harmonics" -> 19, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 9, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 10, "harmonics" -> 42, "invariants" -> 2, "p" -> 1|>,
        <|"J" -> 10, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>
      },
      "determinant" -> "A1u",
      "euler" -> "rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler",
      "generating_function" -> <|
        "denominator" -> {2, 2, 6, 6},
        "numerators" -> {
          <|
            "coefficients" -> {1, 0, 3, 0, 0, 0, 11, 0, -15},
            "irrep_id" -> "A1g",
            "parity" -> "(-1)^J"
          |>,
          <|
            "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 15, 0, -11, 0, 0, 0, -3, 0, -1},
            "irrep_id" -> "A1u",
            "parity" -> "-(-1)^J"
          |>
        }
      |>,
      "norm" -> <|
        "divisor" -> <|"coefficient" -> 2, "constant" -> 1, "index_symbol" -> "J"|>,
        "rule" -> "the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)",
        "volume" -> "rotation/D6h#/fundamental_domain/volumes/domain"
      |>,
      "rule" -> "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
      "trivial" -> "A1g"
    |>,
    "space" -> <|
      "lens" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
      "name" -> "prism space"
    |>,
    "volumes" -> <|
      "cell" -> <|"coefficient" -> {2, 3}, "dimension" -> 3, "pi_power" -> 2|>,
      "domain" -> <|"coefficient" -> {2, 3}, "dimension" -> 3, "pi_power" -> 2|>,
      "group" -> <|"coefficient" -> {24, 1}, "dimension" -> 0, "pi_power" -> 0|>,
      "o3" -> <|"coefficient" -> {16, 1}, "dimension" -> 3, "pi_power" -> 2|>
    |>
  |>,
  "fusion" -> <|
    "identity" -> "A1g",
    "irreps" -> {"A1g", "A2g", "B1g", "B2g", "E1g", "E2g", "A1u", "A2u", "B1u", "B2u", "E1u", "E2u"},
    "kind" -> "table",
    "n_irreps" -> 12,
    "products" -> {
      <|
        "a" -> "A1g",
        "antisymmetric" -> {},
        "b" -> "A1g",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "A2g",
        "diagonal" -> False,
        "display" -> "A_2g",
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B1g",
        "diagonal" -> False,
        "display" -> "B_1g",
        "terms" -> {<|"irrep" -> "B1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B2g",
        "diagonal" -> False,
        "display" -> "B_2g",
        "terms" -> {<|"irrep" -> "B2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1g",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E2g",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "B_1u",
        "terms" -> {<|"irrep" -> "B1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "B_2u",
        "terms" -> {<|"irrep" -> "B2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "antisymmetric" -> {},
        "b" -> "A2g",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B1g",
        "diagonal" -> False,
        "display" -> "B_2g",
        "terms" -> {<|"irrep" -> "B2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B2g",
        "diagonal" -> False,
        "display" -> "B_1g",
        "terms" -> {<|"irrep" -> "B1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1g",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E2g",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "B_2u",
        "terms" -> {<|"irrep" -> "B2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "B_1u",
        "terms" -> {<|"irrep" -> "B1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "antisymmetric" -> {},
        "b" -> "B1g",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B2g",
        "diagonal" -> False,
        "display" -> "A_2g",
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E1g",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E2g",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "B_1u",
        "terms" -> {<|"irrep" -> "B1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "B_2u",
        "terms" -> {<|"irrep" -> "B2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "antisymmetric" -> {},
        "b" -> "B2g",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E1g",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E2g",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "B_2u",
        "terms" -> {<|"irrep" -> "B2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "B_1u",
        "terms" -> {<|"irrep" -> "B1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "antisymmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "b" -> "E1g",
        "diagonal" -> True,
        "display" -> "A_1g + {A_2g} + E_2g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E2g",
        "diagonal" -> False,
        "display" -> "B_1g + B_2g + E_1g",
        "terms" -> {
          <|"irrep" -> "B1g", "mult" -> 1|>,
          <|"irrep" -> "B2g", "mult" -> 1|>,
          <|"irrep" -> "E1g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_2u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E2u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "B_1u + B_2u + E_1u",
        "terms" -> {
          <|"irrep" -> "B1u", "mult" -> 1|>,
          <|"irrep" -> "B2u", "mult" -> 1|>,
          <|"irrep" -> "E1u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2g",
        "antisymmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "b" -> "E2g",
        "diagonal" -> True,
        "display" -> "A_1g + {A_2g} + E_2g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "A1u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "B_1u + B_2u + E_1u",
        "terms" -> {
          <|"irrep" -> "B1u", "mult" -> 1|>,
          <|"irrep" -> "B2u", "mult" -> 1|>,
          <|"irrep" -> "E1u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_2u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E2u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "A1u",
        "antisymmetric" -> {},
        "b" -> "A1u",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "A2u",
        "diagonal" -> False,
        "display" -> "A_2g",
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "B_1g",
        "terms" -> {<|"irrep" -> "B1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "B_2g",
        "terms" -> {<|"irrep" -> "B2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "antisymmetric" -> {},
        "b" -> "A2u",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "B1u",
        "diagonal" -> False,
        "display" -> "B_2g",
        "terms" -> {<|"irrep" -> "B2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "B_1g",
        "terms" -> {<|"irrep" -> "B1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1u",
        "antisymmetric" -> {},
        "b" -> "B1u",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1u",
        "b" -> "B2u",
        "diagonal" -> False,
        "display" -> "A_2g",
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1u",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1u",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2u",
        "antisymmetric" -> {},
        "b" -> "B2u",
        "diagonal" -> True,
        "display" -> "A_1g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2u",
        "b" -> "E1u",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2u",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "antisymmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "b" -> "E1u",
        "diagonal" -> True,
        "display" -> "A_1g + {A_2g} + E_2g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E2u",
        "diagonal" -> False,
        "display" -> "B_1g + B_2g + E_1g",
        "terms" -> {
          <|"irrep" -> "B1g", "mult" -> 1|>,
          <|"irrep" -> "B2g", "mult" -> 1|>,
          <|"irrep" -> "E1g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2u",
        "antisymmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "b" -> "E2u",
        "diagonal" -> True,
        "display" -> "A_1g + {A_2g} + E_2g",
        "symmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>
    }
  |>,
  "group" -> <|
    "abstract_type" -> "Z_2 x Z_2 x S_3",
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
    "altmann_T" -> 35,
    "automorphisms" -> <|
      "class_orbits" -> {{"E"}, {"C6", "S6", "S3"}, {"C3"}, {"C2", "i", "sh"}, {"C2p", "C2pp", "sv", "sd"}},
      "induced_class_orbits" -> {{"E"}, {"C6"}, {"C3"}, {"C2"}, {"C2p", "C2pp"}, {"i"}, {"sh"}, {"S6"}, {"S3"}, {"sv", "sd"}},
      "induced_irrep_orbits" -> {
        {"A1g"},
        {"A2g"},
        {"B1g", "B2g"},
        {"E1g"},
        {"E2g"},
        {"A1u"},
        {"A2u"},
        {"B1u", "B2u"},
        {"E1u"},
        {"E2u"}
      },
      "induced_order" -> 12,
      "inner_order" -> 6,
      "irrep_orbits" -> {
        {"A1g"},
        {"A2g"},
        {"B1g", "B2g", "A1u", "A2u", "B1u", "B2u"},
        {"E1g", "E1u", "E2u"},
        {"E2g"}
      },
      "order" -> 144,
      "outer_order" -> 24
    |>,
    "center" -> <|
      "index" -> 6,
      "node" -> "n10",
      "o3_class" -> "C2h",
      "order" -> 4,
      "schoenflies" -> "C_2h"
    |>,
    "centralizer" -> <|"normalizer_index" -> 12, "schoenflies" -> "C_2h"|>,
    "commutator_subgroup" -> <|
      "index" -> 8,
      "node" -> "n08",
      "o3_class" -> "C3",
      "order" -> 3,
      "schoenflies" -> "C_3"
    |>,
    "contains_inversion" -> True,
    "contains_sigma_h" -> True,
    "conway_smith" -> "+-D_12",
    "crystal_family" -> "hexagonal",
    "crystal_system" -> "hexagonal",
    "crystallographic" -> True,
    "determinant_character" -> "A1u",
    "family" -> <|"N" -> 6, "name" -> "Dnh"|>,
    "gap_smallgroup_id" -> {24, 14},
    "hermann_mauguin" -> "6/mmm",
    "hk" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "ihrig_golubitsky" -> "D_6 (+) Z_2^c",
    "lattices" -> {<|"bravais" -> "hP", "holohedry" -> "D_6h"|>},
    "laue_class" -> <|"index" -> 1, "schoenflies" -> "D_6h"|>,
    "normalizer" -> <|"index" -> 2, "schoenflies" -> "D_12h"|>,
    "o3_conjugates" -> {},
    "olive" -> "D_6 + Z_2^c",
    "orbifold" -> "*226",
    "order" -> 24,
    "polar" -> False,
    "principal_axis" -> {0, 0, 1},
    "product_form" -> <|
      "count" -> <|"direct" -> 16, "semidirect" -> 41|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n24",
            "o3_class" -> "D6",
            "order" -> 12,
            "schoenflies" -> "D_6"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n04",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "D_6 x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n24",
            "o3_class" -> "D6",
            "order" -> 12,
            "schoenflies" -> "D_6"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_6 x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "sd", "sv"},
            "class_size" -> 1,
            "node" -> "n26",
            "o3_class" -> "C6v",
            "order" -> 12,
            "schoenflies" -> "C_6v"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n04",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "C_6v x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "sd", "sv"},
            "class_size" -> 1,
            "node" -> "n26",
            "o3_class" -> "C6v",
            "order" -> 12,
            "schoenflies" -> "C_6v"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_6v x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S6", "i", "sd"},
            "class_size" -> 1,
            "node" -> "n27",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 1,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3d x C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S6", "i", "sd"},
            "class_size" -> 1,
            "node" -> "n27",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3d x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S3", "sh", "sv"},
            "class_size" -> 1,
            "node" -> "n28",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 1,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3h x C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S3", "sh", "sv"},
            "class_size" -> 1,
            "node" -> "n28",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n04",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "D_3h x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S6", "i", "sv"},
            "class_size" -> 1,
            "node" -> "n29",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 1,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3d x C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S6", "i", "sv"},
            "class_size" -> 1,
            "node" -> "n29",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3d x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S3", "sd", "sh"},
            "class_size" -> 1,
            "node" -> "n30",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E"},
            "class_size" -> 1,
            "node" -> "n01",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3h x C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S3", "sd", "sh"},
            "class_size" -> 1,
            "node" -> "n30",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n04",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "D_3h x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n17",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "D_3 x C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n18",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "D_3 x C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n21",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3v x C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sd"},
            "class_size" -> 1,
            "node" -> "n22",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3v x C_2h"
        |>
      },
      "rotation_subgroup" -> <|
        "improper_complements" -> {
          <|"kind" -> "direct", "node" -> "n04", "o3_class" -> "S2", "schoenflies" -> "C_i"|>,
          <|"kind" -> "direct", "node" -> "n05", "o3_class" -> "C1v", "schoenflies" -> "C_s"|>,
          <|
            "kind" -> "semidirect",
            "node" -> "n06",
            "o3_class" -> "C1v",
            "schoenflies" -> "C_s"
          |>,
          <|
            "kind" -> "semidirect",
            "node" -> "n07",
            "o3_class" -> "C1v",
            "schoenflies" -> "C_s"
          |>
        },
        "index" -> 2,
        "node" -> "n24",
        "o3_class" -> "D6",
        "schoenflies" -> "D_6"
      |>,
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n24",
            "o3_class" -> "D6",
            "order" -> 12,
            "schoenflies" -> "D_6"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 3,
            "node" -> "n06",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_6 : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n24",
            "o3_class" -> "D6",
            "order" -> 12,
            "schoenflies" -> "D_6"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sd"},
            "class_size" -> 3,
            "node" -> "n07",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_6 : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "S3", "S6", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n25",
            "o3_class" -> "C6h",
            "order" -> 12,
            "schoenflies" -> "C_6h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E"},
            "class_size" -> 3,
            "node" -> "n02",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_6h : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "S3", "S6", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n25",
            "o3_class" -> "C6h",
            "order" -> 12,
            "schoenflies" -> "C_6h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n03",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_6h : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "S3", "S6", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n25",
            "o3_class" -> "C6h",
            "order" -> 12,
            "schoenflies" -> "C_6h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 3,
            "node" -> "n06",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_6h : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "S3", "S6", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n25",
            "o3_class" -> "C6h",
            "order" -> 12,
            "schoenflies" -> "C_6h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sd"},
            "class_size" -> 3,
            "node" -> "n07",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_6h : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "sd", "sv"},
            "class_size" -> 1,
            "node" -> "n26",
            "o3_class" -> "C6v",
            "order" -> 12,
            "schoenflies" -> "C_6v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E"},
            "class_size" -> 3,
            "node" -> "n02",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_6v : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "sd", "sv"},
            "class_size" -> 1,
            "node" -> "n26",
            "o3_class" -> "C6v",
            "order" -> 12,
            "schoenflies" -> "C_6v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n03",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "C_6v : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S6", "i", "sd"},
            "class_size" -> 1,
            "node" -> "n27",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n03",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3d : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S6", "i", "sd"},
            "class_size" -> 1,
            "node" -> "n27",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 3,
            "node" -> "n06",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3d : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S3", "sh", "sv"},
            "class_size" -> 1,
            "node" -> "n28",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n03",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3h : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S3", "sh", "sv"},
            "class_size" -> 1,
            "node" -> "n28",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sd"},
            "class_size" -> 3,
            "node" -> "n07",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3h : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S6", "i", "sv"},
            "class_size" -> 1,
            "node" -> "n29",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E"},
            "class_size" -> 3,
            "node" -> "n02",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3d : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S6", "i", "sv"},
            "class_size" -> 1,
            "node" -> "n29",
            "o3_class" -> "D3d",
            "order" -> 12,
            "schoenflies" -> "D_3d"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sd"},
            "class_size" -> 3,
            "node" -> "n07",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3d : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S3", "sd", "sh"},
            "class_size" -> 1,
            "node" -> "n30",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E"},
            "class_size" -> 3,
            "node" -> "n02",
            "o3_class" -> "C2",
            "order" -> 2,
            "schoenflies" -> "C_2"
          |>,
          "symbol" -> "D_3h : C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S3", "sd", "sh"},
            "class_size" -> 1,
            "node" -> "n30",
            "o3_class" -> "D3h",
            "order" -> 12,
            "schoenflies" -> "D_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sv"},
            "class_size" -> 3,
            "node" -> "n06",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "D_3h : C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n16",
            "o3_class" -> "C6",
            "order" -> 6,
            "schoenflies" -> "C_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "i", "sd"},
            "class_size" -> 3,
            "node" -> "n12",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_6 : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n16",
            "o3_class" -> "C6",
            "order" -> 6,
            "schoenflies" -> "C_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "sh", "sv"},
            "class_size" -> 3,
            "node" -> "n13",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_6 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n16",
            "o3_class" -> "C6",
            "order" -> 6,
            "schoenflies" -> "C_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "i", "sv"},
            "class_size" -> 3,
            "node" -> "n14",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_6 : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E"},
            "class_size" -> 1,
            "node" -> "n16",
            "o3_class" -> "C6",
            "order" -> 6,
            "schoenflies" -> "C_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "sd", "sh"},
            "class_size" -> 3,
            "node" -> "n15",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_6 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n17",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "sd", "sv"},
            "class_size" -> 3,
            "node" -> "n11",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "D_3 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n17",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "i", "sv"},
            "class_size" -> 3,
            "node" -> "n14",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "D_3 : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2p", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n17",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "sd", "sh"},
            "class_size" -> 3,
            "node" -> "n15",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "D_3 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n18",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "sd", "sv"},
            "class_size" -> 3,
            "node" -> "n11",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "D_3 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n18",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "i", "sd"},
            "class_size" -> 3,
            "node" -> "n12",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "D_3 : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2pp", "C3", "E"},
            "class_size" -> 1,
            "node" -> "n18",
            "o3_class" -> "D3",
            "order" -> 6,
            "schoenflies" -> "D_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "sh", "sv"},
            "class_size" -> 3,
            "node" -> "n13",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "D_3 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S6", "i"},
            "class_size" -> 1,
            "node" -> "n19",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n09",
            "o3_class" -> "D2",
            "order" -> 4,
            "schoenflies" -> "D_2"
          |>,
          "symbol" -> "S_6 : D_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S6", "i"},
            "class_size" -> 1,
            "node" -> "n19",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "sd", "sv"},
            "class_size" -> 3,
            "node" -> "n11",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "S_6 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S6", "i"},
            "class_size" -> 1,
            "node" -> "n19",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "sh", "sv"},
            "class_size" -> 3,
            "node" -> "n13",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "S_6 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S6", "i"},
            "class_size" -> 1,
            "node" -> "n19",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "sd", "sh"},
            "class_size" -> 3,
            "node" -> "n15",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "S_6 : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "class_size" -> 1,
            "node" -> "n20",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n09",
            "o3_class" -> "D2",
            "order" -> 4,
            "schoenflies" -> "D_2"
          |>,
          "symbol" -> "C_3h : D_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "class_size" -> 1,
            "node" -> "n20",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "sd", "sv"},
            "class_size" -> 3,
            "node" -> "n11",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_3h : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "class_size" -> 1,
            "node" -> "n20",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "i", "sd"},
            "class_size" -> 3,
            "node" -> "n12",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3h : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "class_size" -> 1,
            "node" -> "n20",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "i", "sv"},
            "class_size" -> 3,
            "node" -> "n14",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3h : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n21",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n09",
            "o3_class" -> "D2",
            "order" -> 4,
            "schoenflies" -> "D_2"
          |>,
          "symbol" -> "C_3v : D_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n21",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "i", "sd"},
            "class_size" -> 3,
            "node" -> "n12",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3v : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "class_size" -> 1,
            "node" -> "n21",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "sd", "sh"},
            "class_size" -> 3,
            "node" -> "n15",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_3v : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sd"},
            "class_size" -> 1,
            "node" -> "n22",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E"},
            "class_size" -> 3,
            "node" -> "n09",
            "o3_class" -> "D2",
            "order" -> 4,
            "schoenflies" -> "D_2"
          |>,
          "symbol" -> "C_3v : D_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sd"},
            "class_size" -> 1,
            "node" -> "n22",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2p", "E", "sh", "sv"},
            "class_size" -> 3,
            "node" -> "n13",
            "o3_class" -> "C2v",
            "order" -> 4,
            "schoenflies" -> "C_2v"
          |>,
          "symbol" -> "C_3v : C_2v"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E", "sd"},
            "class_size" -> 1,
            "node" -> "n22",
            "o3_class" -> "C3v",
            "order" -> 6,
            "schoenflies" -> "C_3v"
          |>,
          "K" -> <|
            "class_ids" -> {"C2pp", "E", "i", "sv"},
            "class_size" -> 3,
            "node" -> "n14",
            "o3_class" -> "C2h",
            "order" -> 4,
            "schoenflies" -> "C_2h"
          |>,
          "symbol" -> "C_3v : C_2h"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "E"},
            "class_size" -> 1,
            "node" -> "n08",
            "o3_class" -> "C3",
            "order" -> 3,
            "schoenflies" -> "C_3"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E", "i", "sd", "sh", "sv"},
            "class_size" -> 3,
            "node" -> "n23",
            "o3_class" -> "D2h",
            "order" -> 8,
            "schoenflies" -> "D_2h"
          |>,
          "symbol" -> "C_3 : D_2h"
        |>
      }
    |>,
    "rotation_subgroup" -> "D_6",
    "schoenflies" -> "D_6h",
    "schur_multiplier" -> <|
      "invariants" -> {2, 2, 2},
      "order" -> 8,
      "other_classes" -> 6,
      "spinor_class" -> "nontrivial"
    |>,
    "symmetry_number" -> 12,
    "type" -> "II"
  |>,
  "invariants" -> <|
    "hilbert_series" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>,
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
        "degree" -> 6,
        "generator" -> True,
        "poly" -> <|"0,6,0" -> -1, "2,4,0" -> 15, "4,2,0" -> -15, "6,0,0" -> 1|>,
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
          <|"a" -> 1, "b" -> 5, "count" -> 7|>,
          <|"a" -> 2, "b" -> 1, "count" -> 0|>,
          <|"a" -> 2, "b" -> 2, "count" -> 6|>,
          <|"a" -> 2, "b" -> 3, "count" -> 0|>,
          <|"a" -> 2, "b" -> 4, "count" -> 11|>,
          <|"a" -> 3, "b" -> 1, "count" -> 4|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 11|>,
          <|"a" -> 4, "b" -> 1, "count" -> 0|>,
          <|"a" -> 4, "b" -> 2, "count" -> 11|>,
          <|"a" -> 5, "b" -> 1, "count" -> 7|>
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
          <|"a" -> 2, "b" -> 4, "count" -> 11|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 2|>,
          <|"a" -> 4, "b" -> 2, "count" -> 11|>,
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
          <|"a" -> 1, "b" -> 5, "count" -> 7|>,
          <|"a" -> 2, "b" -> 1, "count" -> 1|>,
          <|"a" -> 2, "b" -> 2, "count" -> 6|>,
          <|"a" -> 2, "b" -> 3, "count" -> 3|>,
          <|"a" -> 2, "b" -> 4, "count" -> 11|>,
          <|"a" -> 3, "b" -> 1, "count" -> 4|>,
          <|"a" -> 3, "b" -> 2, "count" -> 3|>,
          <|"a" -> 3, "b" -> 3, "count" -> 11|>,
          <|"a" -> 4, "b" -> 1, "count" -> 2|>,
          <|"a" -> 4, "b" -> 2, "count" -> 11|>,
          <|"a" -> 5, "b" -> 1, "count" -> 7|>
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
    "file" -> "data/level_couplings/D6h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 1,
        "level" -> "A1g",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A2g",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "B1g",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "B2g",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E1g",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E2g", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 3}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 1, 0, 1, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E2g",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E2g", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 3}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 1, 0, 1, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A1u",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "A2u",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "B1u",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "B2u",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E1u",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E2g", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 3}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 1, 0, 1, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E2u",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E2g", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 3}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 1, 0, 1, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 3,
        "level" -> "D(1)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 2|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E1g", "multiplicity" -> 2|>,
            <|"irrep" -> "E2g", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {2, 0, 5, 0, 6}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 3, 0, 1, 0, 3, 0, 2}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {2, 0, 3, 0, 1, 0, 3}|>
        |>
      |>,
      <|
        "dimension" -> 5,
        "level" -> "D(2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 3|>,
            <|"irrep" -> "A2g", "multiplicity" -> 2|>,
            <|"irrep" -> "B1g", "multiplicity" -> 2|>,
            <|"irrep" -> "B2g", "multiplicity" -> 2|>,
            <|"irrep" -> "E1g", "multiplicity" -> 4|>,
            <|"irrep" -> "E2g", "multiplicity" -> 4|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 10,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 6, 0, 14, 0}|>,
          "polar" -> <|"count" -> {3, 0, 11, 0, 19}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 6, 0, 8, 0, 8, 0, 3}|>,
          "polar" -> <|"denominator" -> {2, 6}, "numerator" -> {3, 0, 8, 0, 8, 0, 6}|>
        |>
      |>
    }
  |>,
  "orbifold" -> <|
    "area" -> {1, 6},
    "cone_points" -> {},
    "cross_cap" -> False,
    "euler_characteristic" -> {1, 12},
    "generic" -> <|"orbit" -> 0, "stabilizer_node" -> "n00"|>,
    "mirror" -> <|
      "arcs" -> {
        <|"orbit" -> 2, "side" -> 0, "stabilizer_node" -> "n06"|>,
        <|"orbit" -> 1, "side" -> 1, "stabilizer_node" -> "n05"|>,
        <|"orbit" -> 3, "side" -> 2, "stabilizer_node" -> "n07"|>
      },
      "corners" -> {
        <|
          "direction" -> {0, 0, 1},
          "orbit" -> 6,
          "order" -> 6,
          "stabilizer_node" -> "n26",
          "vertex" -> 0
        |>,
        <|
          "direction" -> {1, 0, 0},
          "orbit" -> 4,
          "order" -> 2,
          "stabilizer_node" -> "n13",
          "vertex" -> 1
        |>,
        <|
          "direction" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          "orbit" -> 5,
          "order" -> 2,
          "stabilizer_node" -> "n15",
          "vertex" -> 2
        |>
      }
    |>,
    "orientable" -> False,
    "orientation_space" -> <|
      "base" -> "rotation/D6#/orbifold",
      "seifert" -> <|
        "b" -> -2,
        "base_orientable" -> True,
        "euler_number" -> {1, 6},
        "fibers" -> {
          <|"alpha" -> 6, "beta" -> 5, "cone_point" -> 0|>,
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
        <|"element" -> 18, "side" -> 0|>,
        <|"element" -> 13, "side" -> 1|>,
        <|"element" -> 21, "side" -> 2|>
      },
      "relators" -> {
        <|"power" -> 2, "side" -> 0, "word" -> {{0, 1}}|>,
        <|"power" -> 2, "side" -> 1, "word" -> {{1, 1}}|>,
        <|"power" -> 2, "side" -> 2, "word" -> {{2, 1}}|>,
        <|"power" -> 6, "vertex_class" -> 0, "word" -> {{2, 1}, {0, 1}}|>,
        <|"power" -> 2, "vertex_class" -> 1, "word" -> {{0, 1}, {1, 1}}|>,
        <|"power" -> 2, "vertex_class" -> 2, "word" -> {{1, 1}, {2, 1}}|>
      }
    |>,
    "region" -> <|
      "angles" -> {{1, 6}, {1, 2}, {1, 2}},
      "contains" -> <|
        "direction" -> {
          (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
          4
        },
        "element" -> 2
      |>,
      "sides" -> {
        <|
          "element" -> 18,
          "from" -> 0,
          "kind" -> "mirror",
          "normal" -> {0, 1, 0},
          "partner" -> 0,
          "sense" -> "same",
          "to" -> 1
        |>,
        <|
          "element" -> 13,
          "from" -> 1,
          "kind" -> "mirror",
          "normal" -> {0, 0, 1},
          "partner" -> 1,
          "sense" -> "same",
          "to" -> 2
        |>,
        <|
          "element" -> 21,
          "from" -> 2,
          "kind" -> "mirror",
          "normal" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          "partner" -> 2,
          "sense" -> "same",
          "to" -> 0
        |>
      },
      "vertex_classes" -> {
        <|"angle_sum" -> {1, 6}, "order" -> 6, "stratum" -> "corner", "vertices" -> {0}|>,
        <|"angle_sum" -> {1, 2}, "order" -> 2, "stratum" -> "corner", "vertices" -> {1}|>,
        <|"angle_sum" -> {1, 2}, "order" -> 2, "stratum" -> "corner", "vertices" -> {2}|>
      },
      "vertices" -> {{0, 0, 1}, {1, 0, 0}, {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0}}
    |>,
    "surface" -> "disk",
    "symbol" -> "rotation/D6h#/group/orbifold"
  |>,
  "permutation_representations" -> <|
    "actions" -> {
      <|
        "class_cycle_types" -> {
          {{1, 24}},
          {{6, 4}},
          {{3, 8}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{6, 4}},
          {{6, 4}},
          {{2, 12}},
          {{2, 12}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
        "degree" -> 24,
        "fixed_dimension" -> 3,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6, 17, 14, 16, 13, 12, 15, 21, 22, 23, 19, 20, 18},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8, 16, 15, 13, 17, 14, 12, 23, 21, 22, 18, 19, 20},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9, 15, 16, 12, 14, 17, 13, 19, 20, 18, 22, 23, 21},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10, 14, 17, 15, 12, 13, 16, 20, 18, 19, 23, 21, 22},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7, 13, 12, 17, 16, 15, 14, 22, 23, 21, 20, 18, 19},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1, 22, 18, 23, 21, 20, 19, 13, 17, 16, 15, 12, 14},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5, 23, 19, 21, 22, 18, 20, 16, 13, 17, 14, 15, 12},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2, 21, 20, 22, 23, 19, 18, 17, 16, 13, 12, 14, 15},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3, 20, 21, 18, 19, 23, 22, 14, 15, 12, 13, 17, 16},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4, 18, 22, 19, 20, 21, 23, 12, 14, 15, 16, 13, 17},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0, 19, 23, 20, 18, 22, 21, 15, 12, 14, 17, 16, 13},
          {12, 17, 16, 15, 14, 13, 22, 23, 21, 20, 18, 19, 0, 5, 4, 3, 2, 1, 10, 11, 9, 8, 6, 7},
          {13, 14, 15, 16, 17, 12, 18, 19, 20, 21, 22, 23, 5, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11},
          {14, 16, 13, 12, 15, 17, 21, 22, 23, 19, 20, 18, 4, 1, 3, 0, 5, 2, 9, 10, 11, 7, 8, 6},
          {15, 13, 17, 14, 12, 16, 23, 21, 22, 18, 19, 20, 3, 2, 0, 4, 1, 5, 11, 9, 10, 6, 7, 8},
          {16, 12, 14, 17, 13, 15, 19, 20, 18, 22, 23, 21, 2, 3, 5, 1, 4, 0, 7, 8, 6, 10, 11, 9},
          {17, 15, 12, 13, 16, 14, 20, 18, 19, 23, 21, 22, 1, 4, 2, 5, 0, 3, 8, 6, 7, 11, 9, 10},
          {18, 23, 21, 20, 19, 22, 13, 17, 16, 15, 12, 14, 10, 6, 11, 9, 8, 7, 0, 4, 3, 2, 5, 1},
          {19, 21, 22, 18, 20, 23, 16, 13, 17, 14, 15, 12, 11, 7, 9, 10, 6, 8, 3, 0, 4, 1, 2, 5},
          {20, 22, 23, 19, 18, 21, 17, 16, 13, 12, 14, 15, 9, 8, 10, 11, 7, 6, 4, 3, 0, 5, 1, 2},
          {21, 18, 19, 23, 22, 20, 14, 15, 12, 13, 17, 16, 8, 9, 6, 7, 11, 10, 1, 2, 5, 0, 4, 3},
          {22, 19, 20, 21, 23, 18, 12, 14, 15, 16, 13, 17, 6, 10, 7, 8, 9, 11, 5, 1, 2, 3, 0, 4},
          {23, 20, 18, 22, 21, 19, 15, 12, 14, 17, 16, 13, 7, 11, 8, 6, 10, 9, 2, 5, 1, 4, 3, 0}
        },
        "seed" -> {1, 2, 4},
        "shape" -> <|"reason" -> "depends-on-the-point", "value" -> Null|>,
        "subgroup_node" -> "n00",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0}
        },
        "seed" -> {1, 2, 0},
        "shape" -> <|"reason" -> "depends-on-the-point", "value" -> Null|>,
        "subgroup_node" -> "n05",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{1, 4}, {2, 4}},
          {{2, 6}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {10, 8, 7, 11, 9, 6, 5, 2, 1, 4, 0, 3},
          {6, 9, 11, 7, 8, 10, 0, 3, 4, 1, 5, 2},
          {9, 7, 6, 10, 11, 8, 1, 5, 2, 3, 4, 0},
          {11, 6, 8, 9, 10, 7, 2, 1, 5, 0, 3, 4},
          {7, 10, 9, 8, 6, 11, 3, 4, 0, 5, 2, 1},
          {8, 11, 10, 6, 7, 9, 4, 0, 3, 2, 1, 5},
          {0, 2, 1, 4, 3, 5, 6, 8, 7, 11, 10, 9},
          {3, 1, 5, 0, 4, 2, 7, 6, 8, 9, 11, 10},
          {4, 5, 2, 3, 0, 1, 8, 7, 6, 10, 9, 11},
          {1, 0, 3, 2, 5, 4, 9, 11, 10, 6, 8, 7},
          {5, 3, 4, 1, 2, 0, 10, 9, 11, 7, 6, 8},
          {2, 4, 0, 5, 1, 3, 11, 10, 9, 8, 7, 6}
        },
        "seed" -> {1, 0, 2},
        "shape" -> "prism",
        "subgroup_node" -> "n06",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{1, 4}, {2, 4}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {8, 11, 10, 6, 7, 9, 3, 4, 0, 5, 2, 1},
          {9, 7, 6, 10, 11, 8, 2, 1, 5, 0, 3, 4},
          {7, 10, 9, 8, 6, 11, 0, 3, 4, 1, 5, 2},
          {6, 9, 11, 7, 8, 10, 4, 0, 3, 2, 1, 5},
          {10, 8, 7, 11, 9, 6, 1, 5, 2, 3, 4, 0},
          {11, 6, 8, 9, 10, 7, 5, 2, 1, 4, 0, 3},
          {2, 4, 0, 5, 1, 3, 9, 11, 10, 6, 8, 7},
          {1, 0, 3, 2, 5, 4, 10, 9, 11, 7, 6, 8},
          {5, 3, 4, 1, 2, 0, 11, 10, 9, 8, 7, 6},
          {0, 2, 1, 4, 3, 5, 7, 6, 8, 9, 11, 10},
          {3, 1, 5, 0, 4, 2, 8, 7, 6, 10, 9, 11},
          {4, 5, 2, 3, 0, 1, 6, 8, 7, 11, 10, 9}
        },
        "seed" -> {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 2},
        "shape" -> "prism",
        "subgroup_node" -> "n07",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{2, 3}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{1, 2}, {2, 2}},
          {{2, 3}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "fixed_dimension" -> 1,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3},
          {5, 4, 3, 2, 1, 0},
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3}
        },
        "seed" -> {1, 0, 0},
        "shape" -> "regular polygon",
        "subgroup_node" -> "n13",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{1, 2}, {2, 2}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "fixed_dimension" -> 1,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {5, 4, 3, 2, 1, 0},
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1}
        },
        "seed" -> {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 0},
        "shape" -> "regular polygon",
        "subgroup_node" -> "n15",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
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
          {{1, 2}},
          {{1, 2}}
        },
        "cosets" -> {0, 6},
        "degree" -> 2,
        "fixed_dimension" -> 1,
        "images" -> {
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
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1}
        },
        "seed" -> {0, 0, 1},
        "shape" -> "segment",
        "subgroup_node" -> "n26",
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
        "images" -> {{0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}},
        "seed" -> {0, 0, 0},
        "shape" -> "point",
        "subgroup_node" -> "n31",
        "uniform_shapes" -> {}
      |>
    },
    "figures" -> {
      <|
        "class_cycle_types" -> {
          {{1, 24}},
          {{6, 4}},
          {{3, 8}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{2, 12}},
          {{6, 4}},
          {{6, 4}},
          {{2, 12}},
          {{2, 12}}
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
          {23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
        "degree" -> 24,
        "figure" -> <|"kind" -> "point", "orbit" -> 0, "vector" -> {1, 2, 4}|>,
        "hands" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        },
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6, 17, 14, 16, 13, 12, 15, 21, 22, 23, 19, 20, 18},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8, 16, 15, 13, 17, 14, 12, 23, 21, 22, 18, 19, 20},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9, 15, 16, 12, 14, 17, 13, 19, 20, 18, 22, 23, 21},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10, 14, 17, 15, 12, 13, 16, 20, 18, 19, 23, 21, 22},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7, 13, 12, 17, 16, 15, 14, 22, 23, 21, 20, 18, 19},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1, 22, 18, 23, 21, 20, 19, 13, 17, 16, 15, 12, 14},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5, 23, 19, 21, 22, 18, 20, 16, 13, 17, 14, 15, 12},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2, 21, 20, 22, 23, 19, 18, 17, 16, 13, 12, 14, 15},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3, 20, 21, 18, 19, 23, 22, 14, 15, 12, 13, 17, 16},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4, 18, 22, 19, 20, 21, 23, 12, 14, 15, 16, 13, 17},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0, 19, 23, 20, 18, 22, 21, 15, 12, 14, 17, 16, 13},
          {12, 17, 16, 15, 14, 13, 22, 23, 21, 20, 18, 19, 0, 5, 4, 3, 2, 1, 10, 11, 9, 8, 6, 7},
          {13, 14, 15, 16, 17, 12, 18, 19, 20, 21, 22, 23, 5, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11},
          {14, 16, 13, 12, 15, 17, 21, 22, 23, 19, 20, 18, 4, 1, 3, 0, 5, 2, 9, 10, 11, 7, 8, 6},
          {15, 13, 17, 14, 12, 16, 23, 21, 22, 18, 19, 20, 3, 2, 0, 4, 1, 5, 11, 9, 10, 6, 7, 8},
          {16, 12, 14, 17, 13, 15, 19, 20, 18, 22, 23, 21, 2, 3, 5, 1, 4, 0, 7, 8, 6, 10, 11, 9},
          {17, 15, 12, 13, 16, 14, 20, 18, 19, 23, 21, 22, 1, 4, 2, 5, 0, 3, 8, 6, 7, 11, 9, 10},
          {18, 23, 21, 20, 19, 22, 13, 17, 16, 15, 12, 14, 10, 6, 11, 9, 8, 7, 0, 4, 3, 2, 5, 1},
          {19, 21, 22, 18, 20, 23, 16, 13, 17, 14, 15, 12, 11, 7, 9, 10, 6, 8, 3, 0, 4, 1, 2, 5},
          {20, 22, 23, 19, 18, 21, 17, 16, 13, 12, 14, 15, 9, 8, 10, 11, 7, 6, 4, 3, 0, 5, 1, 2},
          {21, 18, 19, 23, 22, 20, 14, 15, 12, 13, 17, 16, 8, 9, 6, 7, 11, 10, 1, 2, 5, 0, 4, 3},
          {22, 19, 20, 21, 23, 18, 12, 14, 15, 16, 13, 17, 6, 10, 7, 8, 9, 11, 5, 1, 2, 3, 0, 4},
          {23, 20, 18, 22, 21, 19, 15, 12, 14, 17, 16, 13, 7, 11, 8, 6, 10, 9, 2, 5, 1, 4, 3, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 5, "cos" -> (11/21), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (-19/21), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (-29/42 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 8,
            "cos" -> (-29/42 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 9,
            "cos" -> (-5/6 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 10, "cos" -> (-13/21), "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (-5/6 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 12, "cos" -> -1, "size" -> 1|>,
          <|"copy" -> 13, "cos" -> (-11/21), "size" -> 1|>,
          <|"copy" -> 14, "cos" -> (-9/14), "size" -> 1|>,
          <|"copy" -> 15, "cos" -> (-9/14), "size" -> 1|>,
          <|"copy" -> 16, "cos" -> (-37/42), "size" -> 1|>,
          <|"copy" -> 17, "cos" -> (-37/42), "size" -> 1|>,
          <|"copy" -> 18, "cos" -> (13/21), "size" -> 1|>,
          <|
            "copy" -> 19,
            "cos" -> (5/6 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 20,
            "cos" -> (5/6 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 21,
            "cos" -> (29/42 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 22, "cos" -> (19/21), "size" -> 1|>,
          <|
            "copy" -> 23,
            "cos" -> (29/42 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>
        },
        "rank" -> 24,
        "site_node" -> "n00",
        "subgroup_node" -> "n00",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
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
          {-1, -2, 4},
          {1, -2, -4},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {-1, 2, -4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {-1, -2, -4},
          {1, 2, -4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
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
          {1, -2, 4},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {-1, 2, 4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{3, 4}},
          {{3, 4}},
          {{1, 12}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}, {0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 1, 2, 6, 7, 8, 12, 14, 15, 18, 19, 20},
        "degree" -> 12,
        "figure" -> <|"kind" -> "helix", "vector" -> {1, 2, 0}|>,
        "hands" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 0, 5, 3, 4, 7, 8, 6, 11, 9, 10},
          {2, 0, 1, 4, 5, 3, 8, 6, 7, 10, 11, 9},
          {2, 0, 1, 4, 5, 3, 8, 6, 7, 10, 11, 9},
          {1, 2, 0, 5, 3, 4, 7, 8, 6, 11, 9, 10},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8},
          {4, 5, 3, 2, 0, 1, 10, 11, 9, 8, 6, 7},
          {5, 3, 4, 1, 2, 0, 11, 9, 10, 7, 8, 6},
          {5, 3, 4, 1, 2, 0, 11, 9, 10, 7, 8, 6},
          {3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8},
          {4, 5, 3, 2, 0, 1, 10, 11, 9, 8, 6, 7},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 6, 11, 9, 10, 1, 2, 0, 5, 3, 4},
          {8, 6, 7, 10, 11, 9, 2, 0, 1, 4, 5, 3},
          {8, 6, 7, 10, 11, 9, 2, 0, 1, 4, 5, 3},
          {7, 8, 6, 11, 9, 10, 1, 2, 0, 5, 3, 4},
          {9, 10, 11, 6, 7, 8, 3, 4, 5, 0, 1, 2},
          {10, 11, 9, 8, 6, 7, 4, 5, 3, 2, 0, 1},
          {11, 9, 10, 7, 8, 6, 5, 3, 4, 1, 2, 0},
          {11, 9, 10, 7, 8, 6, 5, 3, 4, 1, 2, 0},
          {9, 10, 11, 6, 7, 8, 3, 4, 5, 0, 1, 2},
          {10, 11, 9, 8, 6, 7, 4, 5, 3, 2, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (1/2), "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (3/5), "same_hand" -> True, "size" -> 1|>,
          <|
            "copy" -> 4,
            "cos" -> (3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "same_hand" -> True,
            "size" -> 1
          |>,
          <|
            "copy" -> 5,
            "cos" -> (-3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "same_hand" -> True,
            "size" -> 1
          |>,
          <|"copy" -> 6, "cos" -> 1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 7, "cos" -> (1/2), "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 8, "cos" -> (1/2), "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 9, "cos" -> (3/5), "same_hand" -> False, "size" -> 1|>,
          <|
            "copy" -> 10,
            "cos" -> (3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "same_hand" -> False,
            "size" -> 1
          |>,
          <|
            "copy" -> 11,
            "cos" -> (-3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "same_hand" -> False,
            "size" -> 1
          |>
        },
        "rank" -> 12,
        "site_node" -> "n05",
        "subgroup_node" -> "n01",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 0},
          {-1, -2, 0},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {1, -2, 0},
          {-1, 2, 0},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{1, 4}, {2, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {5}, {0}, {1}, {2}, {3}, {4}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17},
        "degree" -> 12,
        "figure" -> <|"kind" -> "spinning arrow", "vector" -> {1, 0, 0}|>,
        "hands" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 11, 8, 10, 7, 6, 9},
          {2, 0, 4, 1, 5, 3, 10, 9, 7, 11, 8, 6},
          {3, 5, 1, 4, 0, 2, 9, 10, 6, 8, 11, 7},
          {4, 2, 5, 0, 3, 1, 8, 11, 9, 6, 7, 10},
          {5, 4, 3, 2, 1, 0, 7, 6, 11, 10, 9, 8},
          {0, 2, 1, 4, 3, 5, 6, 7, 9, 8, 11, 10},
          {3, 1, 5, 0, 4, 2, 9, 10, 8, 6, 7, 11},
          {4, 5, 2, 3, 0, 1, 8, 11, 6, 9, 10, 7},
          {1, 0, 3, 2, 5, 4, 11, 8, 7, 10, 9, 6},
          {5, 3, 4, 1, 2, 0, 7, 6, 10, 11, 8, 9},
          {2, 4, 0, 5, 1, 3, 10, 9, 11, 7, 6, 8},
          {6, 11, 10, 9, 8, 7, 0, 5, 4, 3, 2, 1},
          {7, 8, 9, 10, 11, 6, 5, 0, 1, 2, 3, 4},
          {8, 10, 7, 6, 9, 11, 4, 1, 3, 0, 5, 2},
          {9, 7, 11, 8, 6, 10, 3, 2, 0, 4, 1, 5},
          {10, 6, 8, 11, 7, 9, 2, 3, 5, 1, 4, 0},
          {11, 9, 6, 7, 10, 8, 1, 4, 2, 5, 0, 3},
          {7, 9, 8, 11, 10, 6, 5, 0, 2, 1, 4, 3},
          {10, 8, 6, 7, 11, 9, 2, 3, 1, 5, 0, 4},
          {11, 6, 9, 10, 7, 8, 1, 4, 5, 2, 3, 0},
          {8, 7, 10, 9, 6, 11, 4, 1, 0, 3, 2, 5},
          {6, 10, 11, 8, 9, 7, 0, 5, 3, 4, 1, 2},
          {9, 11, 7, 6, 8, 10, 3, 2, 4, 0, 5, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "same_hand" -> True, "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (-1/2), "same_hand" -> True, "size" -> 2|>,
          <|"copy" -> 5, "cos" -> -1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 6, "cos" -> -1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 7, "cos" -> 1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 8, "cos" -> (1/2), "same_hand" -> False, "size" -> 2|>,
          <|"copy" -> 10, "cos" -> (-1/2), "same_hand" -> False, "size" -> 2|>
        },
        "rank" -> 8,
        "site_node" -> "n13",
        "subgroup_node" -> "n02",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {-1, 0, 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{1, 4}, {2, 4}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {5}, {0}, {1}, {2}, {3}, {4}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17},
        "degree" -> 12,
        "figure" -> <|
          "kind" -> "spinning arrow",
          "vector" -> {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 0}
        |>,
        "hands" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 11, 8, 10, 7, 6, 9},
          {2, 0, 4, 1, 5, 3, 10, 9, 7, 11, 8, 6},
          {3, 5, 1, 4, 0, 2, 9, 10, 6, 8, 11, 7},
          {4, 2, 5, 0, 3, 1, 8, 11, 9, 6, 7, 10},
          {5, 4, 3, 2, 1, 0, 7, 6, 11, 10, 9, 8},
          {2, 4, 0, 5, 1, 3, 10, 9, 11, 7, 6, 8},
          {1, 0, 3, 2, 5, 4, 11, 8, 7, 10, 9, 6},
          {5, 3, 4, 1, 2, 0, 7, 6, 10, 11, 8, 9},
          {0, 2, 1, 4, 3, 5, 6, 7, 9, 8, 11, 10},
          {3, 1, 5, 0, 4, 2, 9, 10, 8, 6, 7, 11},
          {4, 5, 2, 3, 0, 1, 8, 11, 6, 9, 10, 7},
          {6, 11, 10, 9, 8, 7, 0, 5, 4, 3, 2, 1},
          {7, 8, 9, 10, 11, 6, 5, 0, 1, 2, 3, 4},
          {8, 10, 7, 6, 9, 11, 4, 1, 3, 0, 5, 2},
          {9, 7, 11, 8, 6, 10, 3, 2, 0, 4, 1, 5},
          {10, 6, 8, 11, 7, 9, 2, 3, 5, 1, 4, 0},
          {11, 9, 6, 7, 10, 8, 1, 4, 2, 5, 0, 3},
          {9, 11, 7, 6, 8, 10, 3, 2, 4, 0, 5, 1},
          {8, 7, 10, 9, 6, 11, 4, 1, 0, 3, 2, 5},
          {6, 10, 11, 8, 9, 7, 0, 5, 3, 4, 1, 2},
          {7, 9, 8, 11, 10, 6, 5, 0, 2, 1, 4, 3},
          {10, 8, 6, 7, 11, 9, 2, 3, 1, 5, 0, 4},
          {11, 6, 9, 10, 7, 8, 1, 4, 5, 2, 3, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "same_hand" -> True, "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (-1/2), "same_hand" -> True, "size" -> 2|>,
          <|"copy" -> 5, "cos" -> -1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 6, "cos" -> -1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 7, "cos" -> 1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 8, "cos" -> (1/2), "same_hand" -> False, "size" -> 2|>,
          <|"copy" -> 10, "cos" -> (-1/2), "same_hand" -> False, "size" -> 2|>
        },
        "rank" -> 8,
        "site_node" -> "n15",
        "subgroup_node" -> "n03",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 0},
          {0, 2, 0},
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), -1, 0},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 1, 0},
          {0, -2, 0},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), -1, 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{1, 12}},
          {{2, 6}},
          {{3, 4}},
          {{6, 2}},
          {{2, 6}},
          {{2, 6}}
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
          {22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "figure" -> <|"kind" -> "line", "vector" -> {1, 2, 4}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 5, "cos" -> (11/21), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (19/21), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (29/42 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 8,
            "cos" -> (29/42 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 9,
            "cos" -> (5/6 + -4/21 Exp[2 Pi I/12] + 2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 10, "cos" -> (13/21), "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (5/6 + 4/21 Exp[2 Pi I/12] + -2/21 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>
        },
        "rank" -> 12,
        "site_node" -> "n00",
        "subgroup_node" -> "n04",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 4},
          {-1, -2, -4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {-1, -2, 4},
          {1, 2, -4},
          {1, -2, -4},
          {-1, 2, 4},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {-1, 2, -4},
          {1, -2, 4},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "figure" -> <|"kind" -> "point", "orbit" -> 1, "vector" -> {1, 2, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 5, "cos" -> -1, "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (-3/5), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 8,
            "cos" -> (3/10 + -4/5 Exp[2 Pi I/12] + 2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 9,
            "cos" -> (-3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 10, "cos" -> (3/5), "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (-3/10 + -4/5 Exp[2 Pi I/12] + 2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>
        },
        "rank" -> 12,
        "site_node" -> "n05",
        "subgroup_node" -> "n05",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 0},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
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
          {-1, -2, 0},
          {1, -2, 0},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {-1, 2, 0},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{1, 4}, {2, 4}},
          {{2, 6}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "figure" -> <|"kind" -> "point", "orbit" -> 2, "vector" -> {1, 0, 2}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {10, 8, 7, 11, 9, 6, 5, 2, 1, 4, 0, 3},
          {6, 9, 11, 7, 8, 10, 0, 3, 4, 1, 5, 2},
          {9, 7, 6, 10, 11, 8, 1, 5, 2, 3, 4, 0},
          {11, 6, 8, 9, 10, 7, 2, 1, 5, 0, 3, 4},
          {7, 10, 9, 8, 6, 11, 3, 4, 0, 5, 2, 1},
          {8, 11, 10, 6, 7, 9, 4, 0, 3, 2, 1, 5},
          {0, 2, 1, 4, 3, 5, 6, 8, 7, 11, 10, 9},
          {3, 1, 5, 0, 4, 2, 7, 6, 8, 9, 11, 10},
          {4, 5, 2, 3, 0, 1, 8, 7, 6, 10, 9, 11},
          {1, 0, 3, 2, 5, 4, 9, 11, 10, 6, 8, 7},
          {5, 3, 4, 1, 2, 0, 10, 9, 11, 7, 6, 8},
          {2, 4, 0, 5, 1, 3, 11, 10, 9, 8, 7, 6}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (9/10), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (7/10), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> (3/5), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (-3/5), "size" -> 1|>,
          <|"copy" -> 7, "cos" -> (-9/10), "size" -> 2|>,
          <|"copy" -> 9, "cos" -> (-7/10), "size" -> 2|>,
          <|"copy" -> 10, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 8,
        "site_node" -> "n06",
        "subgroup_node" -> "n06",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 0, 2},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 2},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 2},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 2},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 2},
          {-1, 0, 2},
          {1, 0, -2},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), -2},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), -2},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), -2},
          {-1, 0, -2},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{1, 4}, {2, 4}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "figure" -> <|
          "kind" -> "point",
          "orbit" -> 3,
          "vector" -> {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 3, 0, 5, 2, 4, 9, 10, 11, 7, 8, 6},
          {2, 0, 4, 1, 5, 3, 11, 9, 10, 6, 7, 8},
          {3, 5, 1, 4, 0, 2, 7, 8, 6, 10, 11, 9},
          {4, 2, 5, 0, 3, 1, 8, 6, 7, 11, 9, 10},
          {5, 4, 3, 2, 1, 0, 10, 11, 9, 8, 6, 7},
          {6, 11, 9, 8, 7, 10, 0, 4, 3, 2, 5, 1},
          {7, 9, 10, 6, 8, 11, 3, 0, 4, 1, 2, 5},
          {8, 10, 11, 7, 6, 9, 4, 3, 0, 5, 1, 2},
          {9, 6, 7, 11, 10, 8, 1, 2, 5, 0, 4, 3},
          {10, 7, 8, 9, 11, 6, 5, 1, 2, 3, 0, 4},
          {11, 8, 6, 10, 9, 7, 2, 5, 1, 4, 3, 0},
          {8, 11, 10, 6, 7, 9, 3, 4, 0, 5, 2, 1},
          {9, 7, 6, 10, 11, 8, 2, 1, 5, 0, 3, 4},
          {7, 10, 9, 8, 6, 11, 0, 3, 4, 1, 5, 2},
          {6, 9, 11, 7, 8, 10, 4, 0, 3, 2, 1, 5},
          {10, 8, 7, 11, 9, 6, 1, 5, 2, 3, 4, 0},
          {11, 6, 8, 9, 10, 7, 5, 2, 1, 4, 0, 3},
          {2, 4, 0, 5, 1, 3, 9, 11, 10, 6, 8, 7},
          {1, 0, 3, 2, 5, 4, 10, 9, 11, 7, 6, 8},
          {5, 3, 4, 1, 2, 0, 11, 10, 9, 8, 7, 6},
          {0, 2, 1, 4, 3, 5, 7, 6, 8, 9, 11, 10},
          {3, 1, 5, 0, 4, 2, 8, 7, 6, 10, 9, 11},
          {4, 5, 2, 3, 0, 1, 6, 8, 7, 11, 10, 9}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (3/4), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (1/4), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> 0, "size" -> 1|>,
          <|"copy" -> 6, "cos" -> (-1/4), "size" -> 2|>,
          <|"copy" -> 8, "cos" -> -1, "size" -> 1|>,
          <|"copy" -> 9, "cos" -> 0, "size" -> 1|>,
          <|"copy" -> 10, "cos" -> (-3/4), "size" -> 2|>
        },
        "rank" -> 8,
        "site_node" -> "n07",
        "subgroup_node" -> "n07",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 2},
          {0, 2, 2},
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), -1, 2},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 1, 2},
          {0, -2, 2},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), -1, 2},
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), -1, -2},
          {0, 2, -2},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), -1, -2},
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, -2},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 1, -2},
          {0, -2, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 8}},
          {{2, 4}},
          {{1, 8}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}},
          {{2, 4}}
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
          {21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 6, 9, 12, 13, 18, 21},
        "degree" -> 8,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 2, 5},
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            }
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> {{0, 1, 2, 3}, {4, 5, 6, 7}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7},
          {1, 0, 3, 2, 5, 4, 7, 6},
          {1, 0, 3, 2, 5, 4, 7, 6},
          {0, 1, 2, 3, 4, 5, 6, 7},
          {0, 1, 2, 3, 4, 5, 6, 7},
          {1, 0, 3, 2, 5, 4, 7, 6},
          {2, 3, 0, 1, 7, 6, 5, 4},
          {2, 3, 0, 1, 7, 6, 5, 4},
          {2, 3, 0, 1, 7, 6, 5, 4},
          {3, 2, 1, 0, 6, 7, 4, 5},
          {3, 2, 1, 0, 6, 7, 4, 5},
          {3, 2, 1, 0, 6, 7, 4, 5},
          {4, 5, 7, 6, 0, 1, 3, 2},
          {5, 4, 6, 7, 1, 0, 2, 3},
          {4, 5, 7, 6, 0, 1, 3, 2},
          {4, 5, 7, 6, 0, 1, 3, 2},
          {5, 4, 6, 7, 1, 0, 2, 3},
          {5, 4, 6, 7, 1, 0, 2, 3},
          {6, 7, 5, 4, 3, 2, 0, 1},
          {6, 7, 5, 4, 3, 2, 0, 1},
          {6, 7, 5, 4, 3, 2, 0, 1},
          {7, 6, 4, 5, 2, 3, 1, 0},
          {7, 6, 4, 5, 2, 3, 1, 0},
          {7, 6, 4, 5, 2, 3, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 5, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 6, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 7, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 8,
        "site_node" -> "n00",
        "subgroup_node" -> "n08",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, -2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, -5},
          {-1, -2, -5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, 2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, -2, 5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, 2, 5}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{1, 2}, {2, 2}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{2, 3}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {0, 1}, {2, 3}, {4, 5}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 1, 2, 12, 14, 15},
        "degree" -> 6,
        "figure" -> <|"kind" -> "helix", "vector" -> {1, 0, 0}|>,
        "hands" -> {{0, 1, 2}, {3, 4, 5}},
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {2, 0, 1, 5, 3, 4},
          {1, 2, 0, 4, 5, 3},
          {0, 1, 2, 3, 4, 5},
          {0, 2, 1, 3, 5, 4},
          {2, 1, 0, 5, 4, 3},
          {1, 0, 2, 4, 3, 5},
          {1, 0, 2, 4, 3, 5},
          {0, 2, 1, 3, 5, 4},
          {2, 1, 0, 5, 4, 3},
          {3, 4, 5, 0, 1, 2},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {5, 3, 4, 2, 0, 1},
          {4, 5, 3, 1, 2, 0},
          {3, 5, 4, 0, 2, 1},
          {5, 4, 3, 2, 1, 0},
          {4, 3, 5, 1, 0, 2},
          {4, 3, 5, 1, 0, 2},
          {3, 5, 4, 0, 2, 1},
          {5, 4, 3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "same_hand" -> True, "size" -> 2|>,
          <|"copy" -> 3, "cos" -> 1, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (1/2), "same_hand" -> False, "size" -> 2|>
        },
        "rank" -> 4,
        "site_node" -> "n13",
        "subgroup_node" -> "n09",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {-1, 0, 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{2, 3}},
          {{2, 3}},
          {{1, 6}},
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 6, 7, 8},
        "degree" -> 6,
        "figure" -> <|"kind" -> "line", "vector" -> {1, 2, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 5, 3, 4},
          {2, 0, 1, 4, 5, 3},
          {2, 0, 1, 4, 5, 3},
          {1, 2, 0, 5, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1},
          {5, 3, 4, 1, 2, 0},
          {5, 3, 4, 1, 2, 0},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 5, 3, 4},
          {2, 0, 1, 4, 5, 3},
          {2, 0, 1, 4, 5, 3},
          {1, 2, 0, 5, 3, 4},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1},
          {5, 3, 4, 1, 2, 0},
          {5, 3, 4, 1, 2, 0},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (3/5), "size" -> 1|>,
          <|
            "copy" -> 4,
            "cos" -> (3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 5,
            "cos" -> (-3/10 + 4/5 Exp[2 Pi I/12] + -2/5 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>
        },
        "rank" -> 6,
        "site_node" -> "n05",
        "subgroup_node" -> "n10",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 0},
          {-1, -2, 0},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {1, -2, 0},
          {-1, 2, 0},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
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
          {{2, 3}},
          {{2, 3}},
          {{2, 3}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{1, 2}, {2, 2}},
          {{1, 2}, {2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 6, 7, 8},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "segment",
          "points" -> {{0, 1, 2}, {0, -1, 2}},
          "shape" -> "segment",
          "vector" -> {0, 1, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 5, 3, 4},
          {2, 0, 1, 4, 5, 3},
          {2, 0, 1, 4, 5, 3},
          {1, 2, 0, 5, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1},
          {5, 3, 4, 1, 2, 0},
          {5, 3, 4, 1, 2, 0},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 2, 0, 1},
          {3, 5, 4, 0, 2, 1},
          {3, 5, 4, 0, 2, 1},
          {5, 4, 3, 1, 0, 2},
          {4, 3, 5, 2, 1, 0},
          {4, 3, 5, 2, 1, 0},
          {5, 4, 3, 1, 0, 2},
          {0, 2, 1, 3, 5, 4},
          {2, 1, 0, 4, 3, 5},
          {1, 0, 2, 5, 4, 3},
          {1, 0, 2, 5, 4, 3},
          {0, 2, 1, 3, 5, 4},
          {2, 1, 0, 4, 3, 5}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 2, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 2|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 2|>
        },
        "rank" -> 4,
        "site_node" -> "n07",
        "subgroup_node" -> "n11",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {0, -1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {0, -1, -2},
          {0, 1, -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{1, 6}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{2, 3}},
          {{1, 2}, {2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|"kind" -> "line", "vector" -> {0, 1, 2}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3},
          {0, 1, 2, 3, 4, 5},
          {5, 4, 3, 2, 1, 0},
          {4, 2, 5, 0, 3, 1},
          {3, 5, 1, 4, 0, 2},
          {2, 0, 4, 1, 5, 3},
          {1, 3, 0, 5, 2, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (9/10), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (7/10), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> (3/5), "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n07",
        "subgroup_node" -> "n12",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {0, -1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {0, -1, 2},
          {0, 1, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{2, 3}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{1, 2}, {2, 2}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|"kind" -> "point", "orbit" -> 4, "vector" -> {1, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3},
          {5, 4, 3, 2, 1, 0},
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (-1/2), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n13",
        "subgroup_node" -> "n13",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {-1, 0, 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{1, 6}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{1, 2}, {2, 2}},
          {{2, 3}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "line",
          "vector" -> {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {0, 1, 2, 3, 4, 5},
          {5, 4, 3, 2, 1, 0},
          {4, 2, 5, 0, 3, 1},
          {3, 5, 1, 4, 0, 2},
          {2, 0, 4, 1, 5, 3},
          {1, 3, 0, 5, 2, 4},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {0, 2, 1, 4, 3, 5},
          {5, 3, 4, 1, 2, 0},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (7/8), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (5/8), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> (1/2), "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n06",
        "subgroup_node" -> "n14",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, -2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, -2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, -2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}},
          {{1, 2}, {2, 2}},
          {{2, 3}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{1, 2}, {2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {2}, {3}, {4}, {5}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "point",
          "orbit" -> 5,
          "vector" -> {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {5, 4, 3, 2, 1, 0},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1},
          {5, 4, 3, 2, 1, 0},
          {0, 1, 2, 3, 4, 5},
          {1, 3, 0, 5, 2, 4},
          {2, 0, 4, 1, 5, 3},
          {3, 5, 1, 4, 0, 2},
          {4, 2, 5, 0, 3, 1},
          {2, 4, 0, 5, 1, 3},
          {1, 0, 3, 2, 5, 4},
          {5, 3, 4, 1, 2, 0},
          {0, 2, 1, 4, 3, 5},
          {3, 1, 5, 0, 4, 2},
          {4, 5, 2, 3, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "size" -> 2|>,
          <|"copy" -> 3, "cos" -> (-1/2), "size" -> 2|>,
          <|"copy" -> 5, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n15",
        "subgroup_node" -> "n15",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 1, 0},
          {0, 2, 0},
          {(2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), -1, 0},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 1, 0},
          {0, -2, 0},
          {(-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), -1, 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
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
          {{2, 2}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}, {1}, {0}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 6, 12, 18},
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
        "site_node" -> "n26",
        "subgroup_node" -> "n16",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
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
        "copies" -> {
          {0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 12, 13},
        "degree" -> 4,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {1, 2, 5},
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {1, -2, -5},
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              -5
            },
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              -5
            }
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> {{0, 1}, {2, 3}},
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n00",
        "subgroup_node" -> "n17",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, -2, -5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, -5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, -2, -5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, 5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, 2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, -2, 5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 12, 13},
        "degree" -> 4,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {1, 2, 5},
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              -5
            },
            {-1, 2, -5},
            {
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              -5
            }
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> {{0, 1}, {2, 3}},
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n00",
        "subgroup_node" -> "n18",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, -5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, -2, -5},
          {-1, -2, -5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, -2, 5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, 2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, 2, 5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 6, 9},
        "degree" -> 4,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {1, 2, 5},
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {-1, -2, -5},
            {
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              -5
            },
            {
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              -5
            }
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n00",
        "subgroup_node" -> "n19",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, -5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, 2, -5},
          {1, -2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, 5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, 2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {1, -2, 5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 6, 9},
        "degree" -> 4,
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
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n05",
        "subgroup_node" -> "n20",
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
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {-1, -2, 0},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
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
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {-1, 2, 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 6, 9},
        "degree" -> 4,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2},
            {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, 2},
            {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, 2}
          },
          "shape" -> "regular polygon",
          "vector" -> {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n06",
        "subgroup_node" -> "n21",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, -2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, -2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, -2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{2, 2}},
          {{1, 4}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 6, 9},
        "degree" -> 4,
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
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {0, 1, 2, 3},
          {0, 1, 2, 3}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n07",
        "subgroup_node" -> "n22",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {0, -1, 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {0, -1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {0, 1, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{1, 1}, {2, 1}},
          {{1, 1}, {2, 1}},
          {{1, 3}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 1}, {2, 1}},
          {{1, 1}, {2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2},
        "degree" -> 3,
        "figure" -> <|"kind" -> "line", "vector" -> {1, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {2, 0, 1},
          {1, 2, 0},
          {0, 1, 2},
          {0, 2, 1},
          {2, 1, 0},
          {1, 0, 2},
          {1, 0, 2},
          {0, 2, 1},
          {2, 1, 0},
          {0, 1, 2},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {2, 0, 1},
          {1, 2, 0},
          {0, 2, 1},
          {2, 1, 0},
          {1, 0, 2},
          {1, 0, 2},
          {0, 2, 1},
          {2, 1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (1/2), "size" -> 2|>
        },
        "rank" -> 2,
        "site_node" -> "n13",
        "subgroup_node" -> "n23",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {-1, 0, 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0}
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
        "cosets" -> {0, 12},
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
        "site_node" -> "n26",
        "subgroup_node" -> "n24",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 6},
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
        "site_node" -> "n26",
        "subgroup_node" -> "n25",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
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
          {{1, 2}},
          {{1, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 6},
        "degree" -> 2,
        "figure" -> <|"kind" -> "point", "orbit" -> 6, "vector" -> {0, 0, 1}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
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
        "site_node" -> "n26",
        "subgroup_node" -> "n26",
        "vertex_shape" -> "segment",
        "vertices" -> {{0, 0, 1}, {0, 0, -1}}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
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
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n07",
        "subgroup_node" -> "n27",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {0, 1, 2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 2},
          {0, -1, -2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {0, -1, 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 2},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), -2},
          {0, 1, -2},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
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
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n13",
        "subgroup_node" -> "n28",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 0, 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {-1, 0, 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2},
            {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, 2},
            {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, 2},
            {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, -2},
            {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, -2},
            {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, -2}
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n06",
        "subgroup_node" -> "n29",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, -2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, -2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(-4/3 Exp[2 Pi I/12] + 2/3 Exp[2 Pi I 3/12]), 0, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), -1, 2},
          {(2/3 Exp[2 Pi I/12] + -1/3 Exp[2 Pi I 3/12]), 1, 2},
          {(4/3 Exp[2 Pi I/12] + -2/3 Exp[2 Pi I 3/12]), 0, -2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), 1, -2},
          {(-2/3 Exp[2 Pi I/12] + 1/3 Exp[2 Pi I 3/12]), -1, -2}
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
            {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
            {0, -1, 0}
          },
          "shape" -> "regular polygon",
          "vector" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {0, 1},
          {0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n15",
        "subgroup_node" -> "n30",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, -1, 0},
          {0, 1, 0},
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0}
        }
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
        "figure" -> <|"kind" -> "point", "orbit" -> 7, "vector" -> {0, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {{0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}},
        "pair_classes" -> {<|"copy" -> 0, "size" -> 1|>},
        "rank" -> 1,
        "site_node" -> "n31",
        "subgroup_node" -> "n31",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {{0, 0, 0}}
      |>
    },
    "marks" -> <|
      "columns" -> {
        "n00",
        "n01",
        "n02",
        "n03",
        "n04",
        "n05",
        "n06",
        "n07",
        "n08",
        "n09",
        "n10",
        "n11",
        "n12",
        "n13",
        "n14",
        "n15",
        "n16",
        "n17",
        "n18",
        "n19",
        "n20",
        "n21",
        "n22",
        "n23",
        "n24",
        "n25",
        "n26",
        "n27",
        "n28",
        "n29",
        "n30",
        "n31"
      },
      "rows" -> {
        {24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 0, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {8, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 2, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 0, 0, 6, 6, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 2, 0, 6, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 2, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 0, 2, 6, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 0, 0, 2, 0, 6, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 4, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 4, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 0, 0, 4, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 0, 0, 0, 4, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {3, 3, 1, 1, 3, 3, 1, 1, 0, 1, 3, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0},
        {2, 2, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0},
        {2, 2, 0, 0, 2, 2, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0},
        {2, 2, 0, 0, 0, 0, 2, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0},
        {2, 0, 2, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0},
        {2, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0},
        {2, 0, 0, 2, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0},
        {2, 0, 0, 2, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0},
        {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
      }
    |>
  |>,
  "schema" -> "point-group-atlas/group/1",
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 6,
      "residues" -> {
        <|"even" -> {0}, "irrep" -> "A_1g", "irrep_id" -> "A1g", "odd" -> {}|>,
        <|"even" -> {0}, "irrep" -> "A_2g", "irrep_id" -> "A2g", "odd" -> {}|>,
        <|"even" -> {3}, "irrep" -> "B_1g", "irrep_id" -> "B1g", "odd" -> {}|>,
        <|"even" -> {3}, "irrep" -> "B_2g", "irrep_id" -> "B2g", "odd" -> {}|>,
        <|"even" -> {1, 5}, "irrep" -> "E_1g", "irrep_id" -> "E1g", "odd" -> {}|>,
        <|"even" -> {2, 4}, "irrep" -> "E_2g", "irrep_id" -> "E2g", "odd" -> {}|>,
        <|"even" -> {}, "irrep" -> "A_1u", "irrep_id" -> "A1u", "odd" -> {0}|>,
        <|"even" -> {}, "irrep" -> "A_2u", "irrep_id" -> "A2u", "odd" -> {0}|>,
        <|"even" -> {}, "irrep" -> "B_1u", "irrep_id" -> "B1u", "odd" -> {3}|>,
        <|"even" -> {}, "irrep" -> "B_2u", "irrep_id" -> "B2u", "odd" -> {3}|>,
        <|"even" -> {}, "irrep" -> "E_1u", "irrep_id" -> "E1u", "odd" -> {1, 5}|>,
        <|"even" -> {}, "irrep" -> "E_2u", "irrep_id" -> "E2u", "odd" -> {2, 4}|>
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
        <|"even" -> "floor(J/6) + 1", "irrep" -> "A_1g", "irrep_id" -> "A1g", "odd" -> "0"|>,
        <|"even" -> "floor(J/6)", "irrep" -> "A_2g", "irrep_id" -> "A2g", "odd" -> "0"|>,
        <|"even" -> "floor((J+3)/6)", "irrep" -> "B_1g", "irrep_id" -> "B1g", "odd" -> "0"|>,
        <|"even" -> "floor((J+3)/6)", "irrep" -> "B_2g", "irrep_id" -> "B2g", "odd" -> "0"|>,
        <|"even" -> "n_6(J,1)", "irrep" -> "E_1g", "irrep_id" -> "E1g", "odd" -> "0"|>,
        <|"even" -> "n_6(J,2)", "irrep" -> "E_2g", "irrep_id" -> "E2g", "odd" -> "0"|>,
        <|"even" -> "0", "irrep" -> "A_1u", "irrep_id" -> "A1u", "odd" -> "floor(J/6)"|>,
        <|"even" -> "0", "irrep" -> "A_2u", "irrep_id" -> "A2u", "odd" -> "floor(J/6) + 1"|>,
        <|"even" -> "0", "irrep" -> "B_1u", "irrep_id" -> "B1u", "odd" -> "floor((J+3)/6)"|>,
        <|"even" -> "0", "irrep" -> "B_2u", "irrep_id" -> "B2u", "odd" -> "floor((J+3)/6)"|>,
        <|"even" -> "0", "irrep" -> "E_1u", "irrep_id" -> "E1u", "odd" -> "n_6(J,1)"|>,
        <|"even" -> "0", "irrep" -> "E_2u", "irrep_id" -> "E2u", "odd" -> "n_6(J,2)"|>
      },
      "parity_label_map" -> <|
        "A_1g" -> "A_1u",
        "A_1u" -> "A_1g",
        "A_2g" -> "A_2u",
        "A_2u" -> "A_2g",
        "B_1g" -> "B_1u",
        "B_1u" -> "B_1g",
        "B_2g" -> "B_2u",
        "B_2u" -> "B_2g",
        "E_1g" -> "E_1u",
        "E_1u" -> "E_1g",
        "E_2g" -> "E_2u",
        "E_2u" -> "E_2g"
      |>,
      "parity_rule" -> "D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)",
      "self_conjugacy_condition" -> "2m = 0 (mod N)",
      "structure_theorem" -> "A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m"
    |>,
    "enumerated" -> <|
      "J_max" -> 10,
      "J_min" -> 0,
      "block_count" -> 81,
      "blocks" -> {
        <|
          "J" -> 0,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 2,
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 2,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_m" -> 2,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "B_1u",
          "irrep_id" -> "B1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "B_2u",
          "irrep_id" -> "B2u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 3,
          "dim" -> 2,
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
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
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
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
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "B_1g",
          "irrep_id" -> "B1g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "B_2g",
          "irrep_id" -> "B2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 4,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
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
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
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
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "B_1u",
          "irrep_id" -> "B1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "B_2u",
          "irrep_id" -> "B2u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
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
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 5,
          "dim" -> 2,
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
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
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 2,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>, <|"e" -> 1, "m" -> -6|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "A_2g",
          "irrep_id" -> "A2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> -1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 6|>, <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "B_1g",
          "irrep_id" -> "B1g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "B_2g",
          "irrep_id" -> "B2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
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
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 6,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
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
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "A_1u",
          "irrep_id" -> "A1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> -1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 6|>, <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 2,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>, <|"e" -> 1, "m" -> -6|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "B_1u",
          "irrep_id" -> "B1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "B_2u",
          "irrep_id" -> "B2u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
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
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 2,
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
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 7,
          "dim" -> 2,
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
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
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 2,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>, <|"e" -> 1, "m" -> -6|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "A_2g",
          "irrep_id" -> "A2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> -1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 6|>, <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "B_1g",
          "irrep_id" -> "B1g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "B_2g",
          "irrep_id" -> "B2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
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
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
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
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 8,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_1u",
          "irrep_id" -> "A1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> -1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 6|>, <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_2u",
          "irrep_id" -> "A2u",
          "kappa" -> 2,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>, <|"e" -> 1, "m" -> -6|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "B_1u",
          "irrep_id" -> "B1u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "B_1u",
          "irrep_id" -> "B1u",
          "kappa" -> 2,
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
          "irrep" -> "B_2u",
          "irrep_id" -> "B2u",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "B_2u",
          "irrep_id" -> "B2u",
          "kappa" -> 2,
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
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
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
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_1u",
          "irrep_id" -> "E1u",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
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
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 9,
          "dim" -> 2,
          "irrep" -> "E_2u",
          "irrep_id" -> "E2u",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "seed_sign" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_1g",
          "irrep_id" -> "A1g",
          "kappa" -> 2,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 6|>, <|"e" -> 1, "m" -> -6|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_2g",
          "irrep_id" -> "A2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 6,
          "seed_sign" -> -1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 6|>, <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "B_1g",
          "irrep_id" -> "B1g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 3|>, <|"e" -> Exp[2 Pi I/4], "m" -> -3|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "B_1g",
          "irrep_id" -> "B1g",
          "kappa" -> 2,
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
          "irrep" -> "B_2g",
          "irrep_id" -> "B2g",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_m" -> 3,
          "seed_sign" -> -1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 3|>, <|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "B_2g",
          "irrep_id" -> "B2g",
          "kappa" -> 2,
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
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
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
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_1g",
          "irrep_id" -> "E1g",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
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
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_m" -> 4,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_m" -> 8,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 2|>
          }
        |>,
        <|
          "J" -> 10,
          "dim" -> 2,
          "irrep" -> "E_2g",
          "irrep_id" -> "E2g",
          "kappa" -> 4,
          "kind" -> "partner_pair",
          "seed_m" -> 10,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> 10|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "m" -> -10|>}, "mu" -> 2|>
          }
        |>
      },
      "vector_count" -> 121
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 6},
      "numerators" -> {
        <|"coefficients" -> {1}, "irrep" -> "A_1g", "irrep_id" -> "A1g"|>,
        <|"coefficients" -> {0, 0, 0, 0, 0, 0, 1}, "irrep" -> "A_2g", "irrep_id" -> "A2g"|>,
        <|"coefficients" -> {0, 0, 0, 0, 1}, "irrep" -> "B_1g", "irrep_id" -> "B1g"|>,
        <|"coefficients" -> {0, 0, 0, 0, 1}, "irrep" -> "B_2g", "irrep_id" -> "B2g"|>,
        <|"coefficients" -> {0, 0, 1, 0, 0, 0, 1}, "irrep" -> "E_1g", "irrep_id" -> "E1g"|>,
        <|"coefficients" -> {0, 0, 1, 0, 1}, "irrep" -> "E_2g", "irrep_id" -> "E2g"|>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "A_1u",
          "irrep_id" -> "A1u"
        |>,
        <|"coefficients" -> {0, 1}, "irrep" -> "A_2u", "irrep_id" -> "A2u"|>,
        <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_1u", "irrep_id" -> "B1u"|>,
        <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_2u", "irrep_id" -> "B2u"|>,
        <|"coefficients" -> {0, 1, 0, 0, 0, 1}, "irrep" -> "E_1u", "irrep_id" -> "E1u"|>,
        <|"coefficients" -> {0, 0, 0, 1, 0, 1}, "irrep" -> "E_2u", "irrep_id" -> "E2u"|>
      }
    |>,
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 16,
    "count" -> 32,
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
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 24, "o3_class" -> "C1", "order" -> 1, "schoenflies" -> "C_1"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5},
        "id" -> "n01",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 5,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 2|>}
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "B",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 2|>}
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C2", "order" -> 2, "schoenflies" -> "C_2"|>,
        "transversal" -> {0, 1, 2, 6, 7, 8, 12, 14, 15, 18, 19, 20}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 6},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 6},
          "setting" -> {
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C2", "order" -> 2, "schoenflies" -> "C_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 9},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 9},
          "setting" -> {
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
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
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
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
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C2", "order" -> 2, "schoenflies" -> "C_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 12},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 12},
          "setting" -> {
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 1,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "S2", "order" -> 2, "schoenflies" -> "S_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 13},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 13},
          "setting" -> {
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 1,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 2|>}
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 18},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 18},
          "setting" -> {
            <|
              "g_class" -> "sv",
              "g_index" -> 18,
              "g_symbol" -> "sigma_v",
              "h_index" -> 1,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 21},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 21},
          "setting" -> {
            <|
              "g_class" -> "sd",
              "g_index" -> 21,
              "g_symbol" -> "sigma_d",
              "h_index" -> 1,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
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
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ap",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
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
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "App",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "Ap", "multiplicity" -> 1|>,
              <|"irrep" -> "App", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "1E1", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 8, "o3_class" -> "C3", "order" -> 3, "schoenflies" -> "C_3"|>,
        "transversal" -> {0, 1, 6, 9, 12, 13, 18, 21}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 5, 10, 6},
            "setting" -> {
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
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
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 6, 5, 10},
            "setting" -> {
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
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
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 6, 10, 5},
            "setting" -> {
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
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
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 10, 5, 6},
            "setting" -> {
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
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
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 10, 6, 5},
            "setting" -> {
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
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
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 5, 6, 10},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> False,
          "distinct_subductions" -> 6,
          "map" -> {0, 5, 6, 10},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 5,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "B2", "multiplicity" -> 1|>,
              <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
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
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B3", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "B2", "multiplicity" -> 1|>,
              <|"irrep" -> "B3", "multiplicity" -> 1|>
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
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "D2", "order" -> 4, "schoenflies" -> "D_2"|>,
        "transversal" -> {0, 1, 2, 12, 14, 15}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 12, 13},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 5, 12, 13},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 5,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 2,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2h", "order" -> 4, "schoenflies" -> "C_2h"|>,
        "transversal" -> {0, 1, 2, 6, 7, 8}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 5, 22, 18},
            "setting" -> {
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "sd",
                "g_index" -> 22,
                "g_symbol" -> "sigma_d",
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
                "irrep" -> "A1g",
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
                "irrep" -> "A2g",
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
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
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "A2", "multiplicity" -> 1|>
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
                "irrep" -> "A1u",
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
                "irrep" -> "A2u",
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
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
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1", "multiplicity" -> 1|>,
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
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "A2", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 5, 18, 22},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 5, 18, 22},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 5,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 18,
              "g_symbol" -> "sigma_v",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B1",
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
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "B1", "multiplicity" -> 1|>,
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
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B1",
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
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "B1", "multiplicity" -> 1|>,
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
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "A2", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2v", "order" -> 4, "schoenflies" -> "C_2v"|>,
        "transversal" -> {0, 1, 2, 6, 7, 8}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 6, 12, 22},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 6, 12, 22},
          "setting" -> {
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 2,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "Ag", "multiplicity" -> 1|>,
              <|"irrep" -> "Bg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "Ag", "multiplicity" -> 1|>,
              <|"irrep" -> "Bg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "Au", "multiplicity" -> 1|>,
              <|"irrep" -> "Bu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "Au", "multiplicity" -> 1|>,
              <|"irrep" -> "Bu", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2h", "order" -> 4, "schoenflies" -> "C_2h"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 6, 18, 13},
            "setting" -> {
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "sv",
                "g_index" -> 18,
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
                "irrep" -> "A1g",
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
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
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
                "irrep" -> "B2g",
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
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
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
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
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
                "irrep" -> "A1u",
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
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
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
                "irrep" -> "B2u",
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
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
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
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 6, 13, 18},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 6, 13, 18},
          "setting" -> {
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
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
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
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
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2v", "order" -> 4, "schoenflies" -> "C_2v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 9, 12, 20},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 9, 12, 20},
          "setting" -> {
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 2,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "Ag", "multiplicity" -> 1|>,
              <|"irrep" -> "Bg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "Ag", "multiplicity" -> 1|>,
              <|"irrep" -> "Bg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "Au", "multiplicity" -> 1|>,
              <|"irrep" -> "Bu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "Au", "multiplicity" -> 1|>,
              <|"irrep" -> "Bu", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2h", "order" -> 4, "schoenflies" -> "C_2h"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 9, 21, 13},
            "setting" -> {
              <|
                "g_class" -> "C2pp",
                "g_index" -> 9,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "sd",
                "g_index" -> 21,
                "g_symbol" -> "sigma_d",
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
                "irrep" -> "A1g",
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
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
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
                "irrep" -> "A1u",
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
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "A1", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "A2",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "A2", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 9, 13, 21},
        "id" -> "n15",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 9, 13, 21},
          "setting" -> {
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A1",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/3], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "A1", "multiplicity" -> 1|>,
              <|"irrep" -> "B1", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "A2",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B2",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "A2", "multiplicity" -> 1|>,
              <|"irrep" -> "B2", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2v", "order" -> 4, "schoenflies" -> "C_2v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5},
        "id" -> "n16",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 3, 5, 4, 2},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 1,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "1E2", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2", "multiplicity" -> 1|>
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "1E2", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C6", "order" -> 6, "schoenflies" -> "C_6"|>,
        "transversal" -> {0, 6, 12, 18}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 6, 7, 8},
        "id" -> "n17",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 6, 7, 8},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "D3", "order" -> 6, "schoenflies" -> "D_3"|>,
        "transversal" -> {0, 1, 12, 13}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 9, 10, 11},
        "id" -> "n18",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 9, 10, 11},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "D3", "order" -> 6, "schoenflies" -> "D_3"|>,
        "transversal" -> {0, 1, 12, 13}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 12, 14, 15},
        "id" -> "n19",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 12, 14, 15},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 3,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "1E1g", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "1E1g", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "1E1u", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1u", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "1E1u", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1u", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "S6", "order" -> 6, "schoenflies" -> "S_6"|>,
        "transversal" -> {0, 1, 6, 9}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 13, 16, 17},
        "id" -> "n20",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 13, 16, 17},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 3,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "1E1p", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1p", "multiplicity" -> 1|>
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
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "1E1pp", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1pp", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C3h", "order" -> 6, "schoenflies" -> "C_3h"|>,
        "transversal" -> {0, 1, 6, 9}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 18, 19, 20},
        "id" -> "n21",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 18, 19, 20},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 18,
              "g_symbol" -> "sigma_v",
              "h_index" -> 3,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C3v", "order" -> 6, "schoenflies" -> "C_3v"|>,
        "transversal" -> {0, 1, 6, 9}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 21, 22, 23},
        "id" -> "n22",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 21,
              "g_symbol" -> "sigma_d",
              "h_index" -> 3,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C3v", "order" -> 6, "schoenflies" -> "C_3v"|>,
        "transversal" -> {0, 1, 6, 9}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 5, 10, 6, 12, 13, 22, 18},
            "setting" -> {
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B2g", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "Ag", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B2u", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3u", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "Au", "multiplicity" -> 1|>,
                  <|"irrep" -> "B1u", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 6, 5, 10, 12, 22, 18, 13},
            "setting" -> {
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1g", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "Ag", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1u", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2u", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "Au", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3u", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 6, 10, 5, 12, 22, 13, 18},
            "setting" -> {
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1g", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "Ag", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1u", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3u", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "Au", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2u", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 10, 5, 6, 12, 18, 22, 13},
            "setting" -> {
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2",
                "g_index" -> 5,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1g", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "Ag", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1u", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2u", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "Au", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3u", "multiplicity" -> 1|>
                }
              |>
            }
          |>,
          <|
            "map" -> {0, 10, 6, 5, 12, 18, 13, 22},
            "setting" -> {
              <|
                "g_class" -> "C2pp",
                "g_index" -> 10,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2p",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {
                  <|"irrep" -> "B1g", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {
                  <|"irrep" -> "Ag", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2g", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {
                  <|"irrep" -> "B1u", "multiplicity" -> 1|>,
                  <|"irrep" -> "B3u", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "Au",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {
                  <|"irrep" -> "Au", "multiplicity" -> 1|>,
                  <|"irrep" -> "B2u", "multiplicity" -> 1|>
                }
              |>
            }
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 5, 6, 10, 12, 13, 18, 22},
        "id" -> "n23",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> False,
          "distinct_subductions" -> 6,
          "map" -> {0, 5, 6, 10, 12, 13, 18, 22},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 5,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 4,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 8,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B3g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B3g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B3g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "B2g", "multiplicity" -> 1|>,
              <|"irrep" -> "B3g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "Ag", "multiplicity" -> 1|>,
              <|"irrep" -> "B1g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B3u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B3u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "B2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B3u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "B2u", "multiplicity" -> 1|>,
              <|"irrep" -> "B3u", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "B1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "Au", "multiplicity" -> 1|>,
              <|"irrep" -> "B1u", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 3, "o3_class" -> "D2h", "order" -> 8, "schoenflies" -> "D_2h"|>,
        "transversal" -> {0, 1, 2}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 2, 3, 4, 5, 9, 10, 11, 7, 8, 6},
            "setting" -> {
              <|
                "g_class" -> "C6",
                "g_index" -> 1,
                "g_symbol" -> "C_6",
                "h_index" -> 1,
                "h_symbol" -> "C_6"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 9,
                "g_symbol" -> "C_2",
                "h_index" -> 6,
                "h_symbol" -> "C_2"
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
                "irrep" -> "A1g",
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
                "irrep" -> "A2g",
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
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
                "irrep" -> "A1u",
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
                "irrep" -> "A2u",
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "id" -> "n24",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 1,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 6,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D6", "order" -> 12, "schoenflies" -> "D_6"|>,
        "transversal" -> {0, 12}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17},
        "id" -> "n25",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 3, 5, 4, 2, 12, 13, 14, 16, 17, 15},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 1,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 6,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {
              <|"irrep" -> "1E1g", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {
              <|"irrep" -> "1E2g", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2g", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Au",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "Bu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {
              <|"irrep" -> "1E1u", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1u", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {
              <|"irrep" -> "1E2u", "multiplicity" -> 1|>,
              <|"irrep" -> "2E2u", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C6h", "order" -> 12, "schoenflies" -> "C_6h"|>,
        "transversal" -> {0, 6}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 2, 3, 4, 5, 21, 22, 23, 19, 20, 18},
            "setting" -> {
              <|
                "g_class" -> "C6",
                "g_index" -> 1,
                "g_symbol" -> "C_6",
                "h_index" -> 1,
                "h_symbol" -> "C_6"
              |>,
              <|
                "g_class" -> "sd",
                "g_index" -> 21,
                "g_symbol" -> "sigma_d",
                "h_index" -> 6,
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
                "irrep" -> "A1g",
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
                "irrep" -> "A2g",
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
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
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
                "irrep" -> "A1u",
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
                "irrep" -> "A2u",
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
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23},
        "id" -> "n26",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 1,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 18,
              "g_symbol" -> "sigma_v",
              "h_index" -> 6,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "E1g",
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
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B1", "multiplicity" -> 1|>}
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2", "multiplicity" -> 1|>}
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
            "irrep" -> "E1u",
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E2", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C6v", "order" -> 12, "schoenflies" -> "C_6v"|>,
        "transversal" -> {0, 6}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23},
        "id" -> "n27",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 6,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D3d", "order" -> 12, "schoenflies" -> "D_3d"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20},
        "id" -> "n28",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 6,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2p", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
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
            "irrep" -> "B2g",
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
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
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
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2pp", "multiplicity" -> 1|>}
          |>,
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
            "irrep" -> "B1u",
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
            "irrep" -> "B2u",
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
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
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
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D3h", "order" -> 12, "schoenflies" -> "D_3h"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20},
        "id" -> "n29",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 19, 20, 18},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 6,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D3d", "order" -> 12, "schoenflies" -> "D_3d"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23},
        "id" -> "n30",
        "monomorphism" -> <|
          "count" -> 6,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 3,
              "g_symbol" -> "C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2pp",
              "g_index" -> 9,
              "g_symbol" -> "C_2",
              "h_index" -> 3,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 13,
              "g_symbol" -> "sigma_h",
              "h_index" -> 6,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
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
            "irrep" -> "A1g",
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
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2p", "multiplicity" -> 1|>}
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
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "A2pp", "multiplicity" -> 1|>}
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
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "A1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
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
            "irrep" -> "A1u",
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
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2pp", "multiplicity" -> 1|>}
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
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "A2p", "multiplicity" -> 1|>}
          |>,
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
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1p",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1pp",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/3], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E1pp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "D3h", "order" -> 12, "schoenflies" -> "D_3h"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 2, 3, 4, 5, 9, 10, 11, 7, 8, 6, 12, 13, 14, 15, 16, 17, 21, 22, 23, 19, 20, 18},
            "setting" -> {
              <|
                "g_class" -> "C6",
                "g_index" -> 1,
                "g_symbol" -> "C_6",
                "h_index" -> 1,
                "h_symbol" -> "C_6"
              |>,
              <|
                "g_class" -> "C2pp",
                "g_index" -> 9,
                "g_symbol" -> "C_2",
                "h_index" -> 6,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 12,
                "g_symbol" -> "i",
                "h_index" -> 12,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1g",
                "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2g",
                "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1g",
                "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2g",
                "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1g",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1g",
                "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E2g",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2g",
                "terms" -> {<|"irrep" -> "E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A1u",
                "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "A2u",
                "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B1u",
                "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "B1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "B2u",
                "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1u",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I/3], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1u",
                "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E2u",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E2u",
                "terms" -> {<|"irrep" -> "E2u", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
        "id" -> "n31",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 1,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 6,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 12,
              "g_symbol" -> "i",
              "h_index" -> 12,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1g",
            "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2g",
            "terms" -> {<|"irrep" -> "A2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1g",
            "terms" -> {<|"irrep" -> "B1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2g",
            "terms" -> {<|"irrep" -> "B2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1g",
            "terms" -> {<|"irrep" -> "E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2g",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2g",
            "terms" -> {<|"irrep" -> "E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A1u",
            "terms" -> {<|"irrep" -> "A1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "A2u",
            "terms" -> {<|"irrep" -> "A2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B1u",
            "terms" -> {<|"irrep" -> "B1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "B2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "B2u",
            "terms" -> {<|"irrep" -> "B2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1u",
            "terms" -> {<|"irrep" -> "E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E2u",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E2u",
            "terms" -> {<|"irrep" -> "E2u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 1, "o3_class" -> "D6h", "order" -> 24, "schoenflies" -> "D_6h"|>,
        "transversal" -> {0}
      |>
    },
    "embeddings_with_alternative_settings" -> 8
  |>,
  "subduction_o3" -> <|
    "J_max_tabulated" -> 20,
    "domain" -> "integer J",
    "embedding" -> <|"id" -> "D_6h/standard"|>,
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "A1g" -> 1,
          "A1u" -> 0,
          "A2g" -> 1,
          "A2u" -> 0,
          "B1g" -> 1,
          "B1u" -> 0,
          "B2g" -> 1,
          "B2u" -> 0,
          "E1g" -> 2,
          "E1u" -> 0,
          "E2g" -> 2,
          "E2u" -> 0
        |>,
        "residues" -> {
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 1,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 1,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 2,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>
        },
        "table" -> {
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 1,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 1,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 1,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 2,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 2,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 3,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 3,
            "E1u" -> 0,
            "E2g" -> 3,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 3,
            "E1u" -> 0,
            "E2g" -> 3,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 3,
            "E1u" -> 0,
            "E2g" -> 4,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 4,
            "E1u" -> 0,
            "E2g" -> 4,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 3,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 4,
            "E1u" -> 0,
            "E2g" -> 4,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 3,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 5,
            "E1u" -> 0,
            "E2g" -> 4,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 3,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 2,
            "B1u" -> 0,
            "B2g" -> 2,
            "B2u" -> 0,
            "E1g" -> 5,
            "E1u" -> 0,
            "E2g" -> 5,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 3,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 5,
            "E1u" -> 0,
            "E2g" -> 5,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 3,
            "A1u" -> 0,
            "A2g" -> 2,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 5,
            "E1u" -> 0,
            "E2g" -> 6,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 2,
            "A1u" -> 0,
            "A2g" -> 3,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 6,
            "E1u" -> 0,
            "E2g" -> 6,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 4,
            "A1u" -> 0,
            "A2g" -> 3,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 6,
            "E1u" -> 0,
            "E2g" -> 6,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 3,
            "A1u" -> 0,
            "A2g" -> 4,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 7,
            "E1u" -> 0,
            "E2g" -> 6,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 4,
            "A1u" -> 0,
            "A2g" -> 3,
            "A2u" -> 0,
            "B1g" -> 3,
            "B1u" -> 0,
            "B2g" -> 3,
            "B2u" -> 0,
            "E1g" -> 7,
            "E1u" -> 0,
            "E2g" -> 7,
            "E2u" -> 0
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "A1g" -> 0,
          "A1u" -> 1,
          "A2g" -> 0,
          "A2u" -> 1,
          "B1g" -> 0,
          "B1u" -> 1,
          "B2g" -> 0,
          "B2u" -> 1,
          "E1g" -> 0,
          "E1u" -> 2,
          "E2g" -> 0,
          "E2u" -> 2
        |>,
        "residues" -> {
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 1
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 1
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 2
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 2,
            "E2g" -> 0,
            "E2u" -> 2
          |>
        },
        "table" -> {
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 0
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 1
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 1
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 1,
            "E2g" -> 0,
            "E2u" -> 2
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 0,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 2,
            "E2g" -> 0,
            "E2u" -> 2
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 2,
            "E2g" -> 0,
            "E2u" -> 2
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 3,
            "E2g" -> 0,
            "E2u" -> 2
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 3,
            "E2g" -> 0,
            "E2u" -> 3
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 3,
            "E2g" -> 0,
            "E2u" -> 3
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 3,
            "E2g" -> 0,
            "E2u" -> 4
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 1,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 4,
            "E2g" -> 0,
            "E2u" -> 4
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 3,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 4,
            "E2g" -> 0,
            "E2u" -> 4
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 3,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 5,
            "E2g" -> 0,
            "E2u" -> 4
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 3,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 2,
            "B2g" -> 0,
            "B2u" -> 2,
            "E1g" -> 0,
            "E1u" -> 5,
            "E2g" -> 0,
            "E2u" -> 5
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 3,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 5,
            "E2g" -> 0,
            "E2u" -> 5
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 3,
            "A2g" -> 0,
            "A2u" -> 2,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 5,
            "E2g" -> 0,
            "E2u" -> 6
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 2,
            "A2g" -> 0,
            "A2u" -> 3,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 6,
            "E2g" -> 0,
            "E2u" -> 6
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 4,
            "A2g" -> 0,
            "A2u" -> 3,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 6,
            "E2g" -> 0,
            "E2u" -> 6
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 3,
            "A2g" -> 0,
            "A2u" -> 4,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 7,
            "E2g" -> 0,
            "E2u" -> 6
          |>,
          <|
            "A1g" -> 0,
            "A1u" -> 4,
            "A2g" -> 0,
            "A2u" -> 3,
            "B1g" -> 0,
            "B1u" -> 3,
            "B2g" -> 0,
            "B2u" -> 3,
            "E1g" -> 0,
            "E1u" -> 7,
            "E2g" -> 0,
            "E2u" -> 7
          |>
        }
      |>
    |>,
    "period" -> 6
  |>,
  "subduction_unitary" -> <|
    "levels" -> {
      <|
        "bases_location" -> "data/subduction_unitary/D6h/E1g.json.gz",
        "chain" -> <|
          "image" -> "C_6v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_1g",
        "irrep_id" -> "E1g",
        "partner_functions" -> {"(x-iy) z", "(x+iy) z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "B_1g",
                "irrep_id" -> "B1g",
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
                "irrep" -> "B_2g",
                "irrep_id" -> "B2g",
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
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
                "irrep" -> "B_1g",
                "irrep_id" -> "B1g",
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
                "irrep" -> "B_2g",
                "irrep_id" -> "B2g",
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
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              <|"coefficients" -> {1}, "irrep" -> "A_1g", "irrep_id" -> "A1g"|>,
              <|"coefficients" -> {0, 0, 0, 0, 0, 0, 1}, "irrep" -> "A_2g", "irrep_id" -> "A2g"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_1g", "irrep_id" -> "B1g"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_2g", "irrep_id" -> "B2g"|>,
              <|"coefficients" -> {0, 1, 0, 0, 0, 1}, "irrep" -> "E_1g", "irrep_id" -> "E1g"|>,
              <|"coefficients" -> {0, 0, 1, 0, 1}, "irrep" -> "E_2g", "irrep_id" -> "E2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_1u", "irrep_id" -> "A1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2u", "irrep_id" -> "A2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1u", "irrep_id" -> "B1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2u", "irrep_id" -> "B2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1u", "irrep_id" -> "E1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2u", "irrep_id" -> "E2u"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 1,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 1,
                "B1u" -> 0,
                "B2g" -> 1,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 1,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 1,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 1,
                "B1u" -> 0,
                "B2g" -> 1,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 1,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 1,
            "B1u" -> 0,
            "B2g" -> 1,
            "B2u" -> 0,
            "E1g" -> 2,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 1,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 1,
              "B1u" -> 0,
              "B2g" -> 1,
              "B2u" -> 0,
              "E1g" -> 1,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 1,
              "B1u" -> 0,
              "B2g" -> 1,
              "B2u" -> 0,
              "E1g" -> 2,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 1,
              "B1u" -> 0,
              "B2g" -> 1,
              "B2u" -> 0,
              "E1g" -> 3,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 2,
              "B1u" -> 0,
              "B2g" -> 2,
              "B2u" -> 0,
              "E1g" -> 3,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 2,
              "B1u" -> 0,
              "B2g" -> 2,
              "B2u" -> 0,
              "E1g" -> 4,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 3,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 1,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1g",
                "irrep_id" -> "E1g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 1,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D6h/E2g.json.gz",
        "chain" -> <|
          "image" -> "C_3v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_2g",
        "irrep_id" -> "E2g",
        "partner_functions" -> {"(x-iy)^2", "(x+iy)^2"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              <|"coefficients" -> {1}, "irrep" -> "A_1g", "irrep_id" -> "A1g"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_2g", "irrep_id" -> "A2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1g", "irrep_id" -> "B1g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2g", "irrep_id" -> "B2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1g", "irrep_id" -> "E1g"|>,
              <|"coefficients" -> {0, 1, 1}, "irrep" -> "E_2g", "irrep_id" -> "E2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_1u", "irrep_id" -> "A1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2u", "irrep_id" -> "A2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1u", "irrep_id" -> "B1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2u", "irrep_id" -> "B2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1u", "irrep_id" -> "E1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2u", "irrep_id" -> "E2u"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 3,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D6h/E1u.json.gz",
        "chain" -> <|
          "image" -> "C_6v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_1u",
        "irrep_id" -> "E1u",
        "partner_functions" -> {"x-iy", "x+iy"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "B_1u",
                "irrep_id" -> "B1u",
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
                "irrep" -> "B_2u",
                "irrep_id" -> "B2u",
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
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
                "irrep" -> "B_1u",
                "irrep_id" -> "B1u",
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
                "irrep" -> "B_2u",
                "irrep_id" -> "B2u",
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
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              <|"coefficients" -> {1}, "irrep" -> "A_1g", "irrep_id" -> "A1g"|>,
              <|"coefficients" -> {0, 0, 0, 0, 0, 0, 1}, "irrep" -> "A_2g", "irrep_id" -> "A2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1g", "irrep_id" -> "B1g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2g", "irrep_id" -> "B2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1g", "irrep_id" -> "E1g"|>,
              <|"coefficients" -> {0, 0, 1, 0, 1}, "irrep" -> "E_2g", "irrep_id" -> "E2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_1u", "irrep_id" -> "A1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "A_2u", "irrep_id" -> "A2u"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_1u", "irrep_id" -> "B1u"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "B_2u", "irrep_id" -> "B2u"|>,
              <|"coefficients" -> {0, 1, 0, 0, 0, 1}, "irrep" -> "E_1u", "irrep_id" -> "E1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_2u", "irrep_id" -> "E2u"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 1,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 1,
                "B2g" -> 0,
                "B2u" -> 1,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 1,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 1,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 1,
                "B2g" -> 0,
                "B2u" -> 1,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 1,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1g" -> 1,
            "A1u" -> 0,
            "A2g" -> 1,
            "A2u" -> 0,
            "B1g" -> 0,
            "B1u" -> 1,
            "B2g" -> 0,
            "B2u" -> 1,
            "E1g" -> 0,
            "E1u" -> 2,
            "E2g" -> 2,
            "E2u" -> 0
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 1,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 1,
              "B2g" -> 0,
              "B2u" -> 1,
              "E1g" -> 0,
              "E1u" -> 1,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 1,
              "B2g" -> 0,
              "B2u" -> 1,
              "E1g" -> 0,
              "E1u" -> 2,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 1,
              "B2g" -> 0,
              "B2u" -> 1,
              "E1g" -> 0,
              "E1u" -> 3,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 2,
              "B2g" -> 0,
              "B2u" -> 2,
              "E1g" -> 0,
              "E1u" -> 3,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 2,
              "B2g" -> 0,
              "B2u" -> 2,
              "E1g" -> 0,
              "E1u" -> 4,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 3,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 1,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1u",
                "irrep_id" -> "E1u",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 1,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>,
      <|
        "bases_location" -> "data/subduction_unitary/D6h/E2u.json.gz",
        "chain" -> <|
          "image" -> "C_6v",
          "kind" -> "U(2) > O(2) > image",
          "rule" -> "Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image"
        |>,
        "dim" -> 2,
        "irrep" -> "E_2u",
        "irrep_id" -> "E2u",
        "partner_functions" -> {"(x-iy)^2 z", "(x+iy)^2 z"},
        "symmetric" -> <|
          "bases" -> <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 0,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {0, 0}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 2,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {1, 1}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "A_1u",
                "irrep_id" -> "A1u",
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
                "irrep" -> "A_2u",
                "irrep_id" -> "A2u",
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
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "l" -> 0,
                "v" -> 4,
                "vectors" -> {<|"components" -> {<|"e" -> 1, "quanta" -> {2, 2}|>}, "mu" -> 1|>}
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
                "irrep" -> "A_1u",
                "irrep_id" -> "A1u",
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
                "irrep" -> "A_2u",
                "irrep_id" -> "A2u",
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
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              <|"coefficients" -> {1}, "irrep" -> "A_1g", "irrep_id" -> "A1g"|>,
              <|"coefficients" -> {0, 0, 0, 0, 0, 0, 1}, "irrep" -> "A_2g", "irrep_id" -> "A2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1g", "irrep_id" -> "B1g"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2g", "irrep_id" -> "B2g"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1g", "irrep_id" -> "E1g"|>,
              <|"coefficients" -> {0, 0, 1, 0, 1}, "irrep" -> "E_2g", "irrep_id" -> "E2g"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_1u", "irrep_id" -> "A1u"|>,
              <|"coefficients" -> {0, 0, 0, 1}, "irrep" -> "A_2u", "irrep_id" -> "A2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_1u", "irrep_id" -> "B1u"|>,
              <|"coefficients" -> {0}, "irrep" -> "B_2u", "irrep_id" -> "B2u"|>,
              <|"coefficients" -> {0}, "irrep" -> "E_1u", "irrep_id" -> "E1u"|>,
              <|"coefficients" -> {0, 1, 0, 0, 0, 1}, "irrep" -> "E_2u", "irrep_id" -> "E2u"|>
            }
          |>,
          "harmonic" -> <|
            "l_max_tabulated" -> 12,
            "table" -> {
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 1
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 1,
                "A2g" -> 0,
                "A2u" -> 1,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 1
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 1
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 1,
                "A2g" -> 0,
                "A2u" -> 1,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 1,
                "E2u" -> 0
              |>,
              <|
                "A1g" -> 0,
                "A1u" -> 0,
                "A2g" -> 0,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 1
              |>,
              <|
                "A1g" -> 1,
                "A1u" -> 0,
                "A2g" -> 1,
                "A2u" -> 0,
                "B1g" -> 0,
                "B1u" -> 0,
                "B2g" -> 0,
                "B2u" -> 0,
                "E1g" -> 0,
                "E1u" -> 0,
                "E2g" -> 0,
                "E2u" -> 0
              |>
            }
          |>,
          "increment" -> <|
            "A1g" -> 1,
            "A1u" -> 1,
            "A2g" -> 1,
            "A2u" -> 1,
            "B1g" -> 0,
            "B1u" -> 0,
            "B2g" -> 0,
            "B2u" -> 0,
            "E1g" -> 0,
            "E1u" -> 0,
            "E2g" -> 2,
            "E2u" -> 2
          |>,
          "period" -> 6,
          "table" -> {
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 1
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 1,
              "A2g" -> 0,
              "A2u" -> 1,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 1
            |>,
            <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 1,
              "A2g" -> 0,
              "A2u" -> 1,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 2
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 2,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 1,
              "A2g" -> 0,
              "A2u" -> 1,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 3
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 3,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 2,
              "A2g" -> 0,
              "A2u" -> 2,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 3
            |>,
            <|
              "A1g" -> 2,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>,
            <|
              "A1g" -> 0,
              "A1u" -> 2,
              "A2g" -> 0,
              "A2u" -> 2,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 4
            |>,
            <|
              "A1g" -> 3,
              "A1u" -> 0,
              "A2g" -> 2,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 4,
              "E2u" -> 0
            |>
          },
          "v_max_tabulated" -> 12
        |>,
        "two_column" -> {
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
                "kappa" -> 1,
                "vectors" -> {<|"components" -> {<|"determinant" -> {}, "e" -> 1|>}, "mu" -> 1|>}
              |>
            },
            "dim" -> 1,
            "n" -> 0,
            "partition" -> {},
            "table" -> <|
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 1
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
                "irrep" -> "E_2g",
                "irrep_id" -> "E2g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 1,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_2g",
                "irrep_id" -> "A2g",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 1,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 2
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_2u",
                "irrep_id" -> "E2u",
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
              "A1g" -> 0,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 1
            |>,
            "twoS" -> 1
          |>,
          <|
            "bases" -> {
              <|
                "dim" -> 1,
                "irrep" -> "A_1g",
                "irrep_id" -> "A1g",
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
              "A1g" -> 1,
              "A1u" -> 0,
              "A2g" -> 0,
              "A2u" -> 0,
              "B1g" -> 0,
              "B1u" -> 0,
              "B2g" -> 0,
              "B2u" -> 0,
              "E1g" -> 0,
              "E1u" -> 0,
              "E2g" -> 0,
              "E2u" -> 0
            |>,
            "twoS" -> 0
          |>
        }
      |>
    }
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "g_classes" -> 32,
      "g_classes_by_order" -> <|"1" -> 1, "12" -> 7, "2" -> 7, "24" -> 1, "3" -> 1, "4" -> 7, "6" -> 7, "8" -> 1|>,
      "o3_classes" -> 20,
      "o3_classes_by_order" -> <|"1" -> 1, "12" -> 5, "2" -> 3, "24" -> 1, "3" -> 1, "4" -> 3, "6" -> 5, "8" -> 1|>,
      "subgroups" -> 54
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
          "upper_elements" -> {0, 5}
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
          "upper_elements" -> {0, 6}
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
          "upper_elements" -> {0, 9}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n04",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 12}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n00",
        "upper" -> "n06",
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
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n00",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 3, 4}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 6, 10}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n01",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 6, 10}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 6, 12, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 6, 13, 18}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n02",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 1,
          "conjugator_symbol" -> "C_6",
          "lower_elements" -> {0, 10},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 5, 6, 10}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 9, 12, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 9, 13, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n03",
        "upper" -> "n18",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 5, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 6, 12, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 9, 12, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n04",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 3, 4, 12, 14, 15}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 5, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 6, 13, 18}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 9, 13, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n05",
        "upper" -> "n20",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 3, 4, 13, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 18},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 5, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 18},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 6, 13, 18}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 2,
          "conjugator_symbol" -> "C_6^5",
          "lower_elements" -> {0, 20},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 9, 12, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n06",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 18},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_v"},
          "upper_elements" -> {0, 3, 4, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 1,
          "conjugator_symbol" -> "C_6",
          "lower_elements" -> {0, 22},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_d"},
          "upper_elements" -> {0, 5, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 1,
          "conjugator_symbol" -> "C_6",
          "lower_elements" -> {0, 22},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_d"},
          "upper_elements" -> {0, 6, 12, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "sigma_d"},
          "upper_elements" -> {0, 9, 13, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n07",
        "upper" -> "n22",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "sigma_d"},
          "upper_elements" -> {0, 3, 4, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n18",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 12, 14, 15}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n20",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 13, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n22",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 3, 4, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n09",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 10},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n09",
        "upper" -> "n24",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 10},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n10",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_h"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n10",
        "upper" -> "n25",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_h"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n11",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 18, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_v", "sigma_d"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n11",
        "upper" -> "n26",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 18, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_v", "sigma_d"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 12, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_d"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n12",
        "upper" -> "n27",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 12, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_d"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n13",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 13, 18},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_h", "sigma_v"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n13",
        "upper" -> "n28",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 13, 18},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_h", "sigma_v"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n14",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 1,
          "conjugator_symbol" -> "C_6",
          "lower_elements" -> {0, 10, 12, 18},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_v"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n14",
        "upper" -> "n29",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9, 12, 20},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_v"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n15",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 1,
          "conjugator_symbol" -> "C_6",
          "lower_elements" -> {0, 10, 13, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_h", "sigma_d"},
          "upper_elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n15",
        "upper" -> "n30",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 9, 13, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_2", "sigma_h", "sigma_d"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n24",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n25",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n26",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n17",
        "upper" -> "n24",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 6, 7, 8},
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
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n17",
        "upper" -> "n27",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 6, 7, 8},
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
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n17",
        "upper" -> "n28",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 6, 7, 8},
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
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n18",
        "upper" -> "n24",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 9, 10, 11},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n18",
        "upper" -> "n29",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 9, 10, 11},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n18",
        "upper" -> "n30",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 9, 10, 11},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n19",
        "upper" -> "n25",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 12, 14, 15},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n19",
        "upper" -> "n27",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 12, 14, 15},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n19",
        "upper" -> "n29",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 12, 14, 15},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n20",
        "upper" -> "n25",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 13, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n20",
        "upper" -> "n28",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 13, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n20",
        "upper" -> "n30",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 13, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n21",
        "upper" -> "n26",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 18, 19, 20},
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
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n21",
        "upper" -> "n28",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 18, 19, 20},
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
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n21",
        "upper" -> "n29",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 18, 19, 20},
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
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n22",
        "upper" -> "n26",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_d", "sigma_d", "sigma_d"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n22",
        "upper" -> "n27",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_d", "sigma_d", "sigma_d"},
          "upper_elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n22",
        "upper" -> "n30",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_d", "sigma_d", "sigma_d"},
          "upper_elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n23",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 6, 10, 12, 13, 18, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "C_2", "C_2", "i", "sigma_h", "sigma_v", "sigma_d"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n24",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2", "C_2", "C_2", "C_2", "C_2", "C_2", "C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n25",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2", "i", "sigma_h", "S_6", "S_6^5", "S_3", "S_3^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n26",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "C_6",
            "C_6^5",
            "C_3",
            "C_3^2",
            "C_2",
            "sigma_v",
            "sigma_v",
            "sigma_v",
            "sigma_d",
            "sigma_d",
            "sigma_d"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n27",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23},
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
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2", "i", "S_6", "S_6^5", "sigma_d", "sigma_d", "sigma_d"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n28",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20},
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
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n29",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>,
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
          "lower_symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2", "i", "S_6", "S_6^5", "sigma_v", "sigma_v", "sigma_v"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n30",
        "upper" -> "n31",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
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
            "sigma_d",
            "sigma_d",
            "sigma_d"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>
    },
    "nodes" -> {
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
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
        "index" -> 24,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C1",
        "o3_schoenflies" -> "C_1",
        "order" -> 1
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5}|>},
          "representative" -> <|
            "class_ids" -> {"C2", "E"},
            "elements" -> {0, 5},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
            "symbols" -> {"E", "C_2"}
          |>
        |>,
        "id" -> "n01",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C2",
        "o3_schoenflies" -> "C_2",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 7}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 8}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "E"},
            "elements" -> {0, 6},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>},
            "symbols" -> {"E", "C_2"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 12,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2",
        "o3_schoenflies" -> "C_2",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 9}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 10}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 11}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "E"},
            "elements" -> {0, 9},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>
            },
            "symbols" -> {"E", "C_2"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 12,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2",
        "o3_schoenflies" -> "C_2",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 12}|>},
          "representative" -> <|
            "class_ids" -> {"E", "i"},
            "elements" -> {0, 12},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "i"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S2",
        "o3_schoenflies" -> "C_i",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 13}|>},
          "representative" -> <|
            "class_ids" -> {"E", "sh"},
            "elements" -> {0, 13},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
            "symbols" -> {"E", "sigma_h"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 18}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 19}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 20}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "sv"},
            "elements" -> {0, 18},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>},
            "symbols" -> {"E", "sigma_v"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 12,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 21}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 22}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 23}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "sd"},
            "elements" -> {0, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "sigma_d"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 12,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}, "node" -> "n25"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 3, 4}|>},
          "representative" -> <|
            "class_ids" -> {"C3", "E"},
            "elements" -> {0, 3, 4},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_3", "C_3^2"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 8,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3",
        "o3_schoenflies" -> "C_3",
        "order" -> 3
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 6, 10}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 5, 7, 11}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 5, 8, 9}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E"},
            "elements" -> {0, 5, 6, 10},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_2", "C_2", "C_2"}
          |>
        |>,
        "id" -> "n09",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "D2",
        "o3_schoenflies" -> "D_2",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 12, 13}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "elements" -> {0, 5, 12, 13},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "i", "sigma_h"}
          |>
        |>,
        "id" -> "n10",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C2h",
        "o3_schoenflies" -> "C_2h",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 18, 22}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 5, 19, 23}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 5, 20, 21}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "sd", "sv"},
            "elements" -> {0, 5, 18, 22},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "sigma_v", "sigma_d"}
          |>
        |>,
        "id" -> "n11",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2v",
        "o3_schoenflies" -> "C_2v",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6, 12, 22}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 7, 12, 23}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 8, 12, 21}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "E", "i", "sd"},
            "elements" -> {0, 6, 12, 22},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "i", "sigma_d"}
          |>
        |>,
        "id" -> "n12",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2h",
        "o3_schoenflies" -> "C_2h",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6, 13, 18}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 7, 13, 19}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 8, 13, 20}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "E", "sh", "sv"},
            "elements" -> {0, 6, 13, 18},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "sigma_h", "sigma_v"}
          |>
        |>,
        "id" -> "n13",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2v",
        "o3_schoenflies" -> "C_2v",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 9, 12, 20}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 10, 12, 18}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 11, 12, 19}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "E", "i", "sv"},
            "elements" -> {0, 9, 12, 20},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "C_2", "i", "sigma_v"}
          |>
        |>,
        "id" -> "n14",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2h",
        "o3_schoenflies" -> "C_2h",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 9, 13, 21}|>,
            <|"conjugator" -> 1, "conjugator_symbol" -> "C_6", "elements" -> {0, 10, 13, 22}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_6^5", "elements" -> {0, 11, 13, 23}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "E", "sd", "sh"},
            "elements" -> {0, 9, 13, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "C_2", "sigma_h", "sigma_d"}
          |>
        |>,
        "id" -> "n15",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 8, 9, 12, 13, 20, 21}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "C2v",
        "o3_schoenflies" -> "C_2v",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}, "node" -> "n25"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 2, 3, 4, 5}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E"},
            "elements" -> {0, 1, 2, 3, 4, 5},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2"}
          |>
        |>,
        "id" -> "n16",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C6",
        "o3_schoenflies" -> "C_6",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 3, 4, 6, 7, 8}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "C3", "E"},
            "elements" -> {0, 3, 4, 6, 7, 8},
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
        "id" -> "n17",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3",
        "o3_schoenflies" -> "D_3",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 3, 4, 9, 10, 11}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "C3", "E"},
            "elements" -> {0, 3, 4, 9, 10, 11},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "axis"
              |>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2"}
          |>
        |>,
        "id" -> "n18",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3",
        "o3_schoenflies" -> "D_3",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}, "node" -> "n25"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 12, 14, 15}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "S6", "i"},
            "elements" -> {0, 3, 4, 12, 14, 15},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "i", "S_6", "S_6^5"}
          |>
        |>,
        "id" -> "n19",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S6",
        "o3_schoenflies" -> "S_6",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}, "node" -> "n25"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 13, 16, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "S3", "sh"},
            "elements" -> {0, 3, 4, 13, 16, 17},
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
        "id" -> "n20",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3h",
        "o3_schoenflies" -> "C_3h",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 18, 19, 20}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "sv"},
            "elements" -> {0, 3, 4, 18, 19, 20},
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
        "id" -> "n21",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3v",
        "o3_schoenflies" -> "C_3v",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "sd"},
            "elements" -> {0, 3, 4, 21, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "sigma_d", "sigma_d", "sigma_d"}
          |>
        |>,
        "id" -> "n22",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3v",
        "o3_schoenflies" -> "C_3v",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "class_size" -> 3,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 6, 10, 12, 13, 18, 22}
            |>,
            <|
              "conjugator" -> 1,
              "conjugator_symbol" -> "C_6",
              "elements" -> {0, 5, 7, 11, 12, 13, 19, 23}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_6^5",
              "elements" -> {0, 5, 8, 9, 12, 13, 20, 21}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "E", "i", "sd", "sh", "sv"},
            "elements" -> {0, 5, 6, 10, 12, 13, 18, 22},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "C_2", "C_2", "i", "sigma_h", "sigma_v", "sigma_d"}
          |>
        |>,
        "id" -> "n23",
        "index" -> 3,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 5, 6, 10, 12, 13, 18, 22}, "node" -> "n23"|>,
        "normalizer_order" -> 8,
        "o3_class" -> "D2h",
        "o3_schoenflies" -> "D_2h",
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "axis"
              |>
            },
            "symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2", "C_2", "C_2", "C_2", "C_2", "C_2", "C_2"}
          |>
        |>,
        "id" -> "n24",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D6",
        "o3_schoenflies" -> "D_6",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}, "node" -> "n25"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "S3", "S6", "i", "sh"},
            "elements" -> {0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_6", "C_6^5", "C_3", "C_3^2", "C_2", "i", "sigma_h", "S_6", "S_6^5", "S_3", "S_3^5"}
          |>
        |>,
        "id" -> "n25",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C6h",
        "o3_schoenflies" -> "C_6h",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C6", "E", "sd", "sv"},
            "elements" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "C_6",
              "C_6^5",
              "C_3",
              "C_3^2",
              "C_2",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_d",
              "sigma_d",
              "sigma_d"
            }
          |>
        |>,
        "id" -> "n26",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C6v",
        "o3_schoenflies" -> "C_6v",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S6", "i", "sd"},
            "elements" -> {0, 3, 4, 6, 7, 8, 12, 14, 15, 21, 22, 23},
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
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2", "i", "S_6", "S_6^5", "sigma_d", "sigma_d", "sigma_d"}
          |>
        |>,
        "id" -> "n27",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3d",
        "o3_schoenflies" -> "D_3d",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "C3", "E", "S3", "sh", "sv"},
            "elements" -> {0, 3, 4, 6, 7, 8, 13, 16, 17, 18, 19, 20},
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
        "id" -> "n28",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3h",
        "o3_schoenflies" -> "D_3h",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S6", "i", "sv"},
            "elements" -> {0, 3, 4, 9, 10, 11, 12, 14, 15, 18, 19, 20},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "axis"
              |>,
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
            "symbols" -> {"E", "C_3", "C_3^2", "C_2", "C_2", "C_2", "i", "S_6", "S_6^5", "sigma_v", "sigma_v", "sigma_v"}
          |>
        |>,
        "id" -> "n29",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3d",
        "o3_schoenflies" -> "D_3d",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2pp", "C3", "E", "S3", "sd", "sh"},
            "elements" -> {0, 3, 4, 9, 10, 11, 13, 16, 17, 21, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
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
              "sigma_d",
              "sigma_d",
              "sigma_d"
            }
          |>
        |>,
        "id" -> "n30",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D3h",
        "o3_schoenflies" -> "D_3h",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 5, 12, 13}, "node" -> "n10"|>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "C2pp", "C3", "C6", "E", "S3", "S6", "i", "sd", "sh", "sv"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "axis"
              |>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "C_6",
              "C_6^5",
              "C_3",
              "C_3^2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "C_2",
              "i",
              "sigma_h",
              "S_6",
              "S_6^5",
              "S_3",
              "S_3^5",
              "sigma_v",
              "sigma_v",
              "sigma_v",
              "sigma_d",
              "sigma_d",
              "sigma_d"
            }
          |>
        |>,
        "id" -> "n31",
        "index" -> 1,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n31"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "D6h",
        "o3_schoenflies" -> "D_6h",
        "order" -> 24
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
      "level" -> "A1g",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "A2g",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "B1g",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "B2g",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 11, "2,1" -> 6, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1g",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 11, "2,1" -> 6, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E2g",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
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
      "level" -> "A1u",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "A2u",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "B1u",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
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
      "level" -> "B2u",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 11, "2,1" -> 6, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1u",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 6, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 6, "1,3" -> 11, "2,1" -> 6, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E2u",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 0, "1,3" -> 25, "2,1" -> 0, "2,2" -> 32, "3,1" -> 25|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 15, "2,2" -> 32, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 15, "1,3" -> 25, "2,1" -> 15, "2,2" -> 32, "3,1" -> 25|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 4, 6}, "numerator" -> {2, 1, 4, 0, 4, 0, 4, 1, 2}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {2, 0, 3, 0, 1, 0, 3}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 20, "1,2" -> 0, "1,3" -> 64, "2,1" -> 0, "2,2" -> 78, "3,1" -> 64|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 37, "2,2" -> 78, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 20, "1,2" -> 37, "1,3" -> 64, "2,1" -> 37, "2,2" -> 78, "3,1" -> 64|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 6}, "numerator" -> {3, 3, 5, 3, 5, 3, 3}|>,
        "polar" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {3, 0, 8, 0, 8, 0, 6}|>
      |>
    |>
  }
|>;
