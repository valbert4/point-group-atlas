(* C12h (C_12h): data/json/C12h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3t = <|
  "cartesian_tensors" -> <|
    "functions" -> {
      <|
        "J" -> 0,
        "irreps" -> {"Ag"},
        "kind" -> "polar",
        "name" -> "s",
        "poly" -> <|"0,0,0" -> 1|>,
        "set" -> "s",
        "single_irrep" -> True,
        "space" -> "polar-0"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"1E1u", "2E1u"},
        "kind" -> "polar",
        "name" -> "p_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> False,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"1E1u", "2E1u"},
        "kind" -> "polar",
        "name" -> "p_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "p",
        "single_irrep" -> False,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"Au"},
        "kind" -> "polar",
        "name" -> "p_z",
        "poly" -> <|"0,0,1" -> 1|>,
        "set" -> "p",
        "single_irrep" -> True,
        "space" -> "polar-1"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"Ag"},
        "kind" -> "polar",
        "name" -> "d_z2",
        "poly" -> <|"0,0,2" -> 2, "0,2,0" -> -1, "2,0,0" -> -1|>,
        "set" -> "d",
        "single_irrep" -> True,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"1E2g", "2E2g"},
        "kind" -> "polar",
        "name" -> "d_x2-y2",
        "poly" -> <|"0,2,0" -> -1, "2,0,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> False,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"1E2g", "2E2g"},
        "kind" -> "polar",
        "name" -> "d_xy",
        "poly" -> <|"1,1,0" -> 1|>,
        "set" -> "d",
        "single_irrep" -> False,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"1E1g", "2E1g"},
        "kind" -> "polar",
        "name" -> "d_yz",
        "poly" -> <|"0,1,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> False,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 2,
        "irreps" -> {"1E1g", "2E1g"},
        "kind" -> "polar",
        "name" -> "d_zx",
        "poly" -> <|"1,0,1" -> 1|>,
        "set" -> "d",
        "single_irrep" -> False,
        "space" -> "polar-2"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"Au"},
        "kind" -> "polar",
        "name" -> "f_z3",
        "poly" -> <|"0,0,3" -> 2, "0,2,1" -> -3, "2,0,1" -> -3|>,
        "set" -> "f",
        "single_irrep" -> True,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E1u", "2E1u"},
        "kind" -> "polar",
        "name" -> "f_xz2",
        "poly" -> <|"1,0,2" -> 4, "1,2,0" -> -1, "3,0,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E1u", "2E1u"},
        "kind" -> "polar",
        "name" -> "f_yz2",
        "poly" -> <|"0,1,2" -> 4, "0,3,0" -> -1, "2,1,0" -> -1|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E2u", "2E2u"},
        "kind" -> "polar",
        "name" -> "f_z(x2-y2)",
        "poly" -> <|"0,2,1" -> -1, "2,0,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E2u", "2E2u"},
        "kind" -> "polar",
        "name" -> "f_xyz",
        "poly" -> <|"1,1,1" -> 1|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E3u", "2E3u"},
        "kind" -> "polar",
        "name" -> "f_x(x2-3y2)",
        "poly" -> <|"1,2,0" -> -3, "3,0,0" -> 1|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 3,
        "irreps" -> {"1E3u", "2E3u"},
        "kind" -> "polar",
        "name" -> "f_y(3x2-y2)",
        "poly" -> <|"0,3,0" -> -1, "2,1,0" -> 3|>,
        "set" -> "f",
        "single_irrep" -> False,
        "space" -> "polar-3"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"1E1g", "2E1g"},
        "kind" -> "axial",
        "name" -> "R_x",
        "poly" -> <|"1,0,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> False,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"1E1g", "2E1g"},
        "kind" -> "axial",
        "name" -> "R_y",
        "poly" -> <|"0,1,0" -> 1|>,
        "set" -> "axial",
        "single_irrep" -> False,
        "space" -> "axial-1"
      |>,
      <|
        "J" -> 1,
        "irreps" -> {"Ag"},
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
            "irrep" -> "Ag",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 1,
        "harmonic_dim" -> 1,
        "id" -> "polar-0",
        "kind" -> "polar",
        "multiplicities" -> <|"Ag" -> 1|>,
        "rank" -> 0
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "Au",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,0" -> Exp[2 Pi I/4], "1,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,0" -> -1 Exp[2 Pi I/4], "1,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "polar-1",
        "kind" -> "polar",
        "multiplicities" -> <|"1E1u" -> 1, "2E1u" -> 1, "Au" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,1,1" -> Exp[2 Pi I/4], "1,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,1" -> -1 Exp[2 Pi I/4], "1,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "1,1,0" -> 2 Exp[2 Pi I/4], "2,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "1,1,0" -> -2 Exp[2 Pi I/4], "2,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "polar-2",
        "kind" -> "polar",
        "multiplicities" -> <|"1E1g" -> 1, "1E2g" -> 1, "2E1g" -> 1, "2E2g" -> 1, "Ag" -> 2|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "Au",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"0,3,0" -> Exp[2 Pi I/4], "1,2,0" -> 1, "2,1,0" -> Exp[2 Pi I/4], "3,0,0" -> 1|>,
              <|"0,1,2" -> Exp[2 Pi I/4], "1,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "0,3,0" -> -1 Exp[2 Pi I/4],
                "1,2,0" -> 1,
                "2,1,0" -> -1 Exp[2 Pi I/4],
                "3,0,0" -> 1
              |>,
              <|"0,1,2" -> -1 Exp[2 Pi I/4], "1,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "1,1,1" -> 2 Exp[2 Pi I/4], "2,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "1,1,1" -> -2 Exp[2 Pi I/4], "2,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "0,3,0" -> -1 Exp[2 Pi I/4],
                "1,2,0" -> -3,
                "2,1,0" -> 3 Exp[2 Pi I/4],
                "3,0,0" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"0,3,0" -> Exp[2 Pi I/4], "1,2,0" -> -3, "2,1,0" -> -3 Exp[2 Pi I/4], "3,0,0" -> 1|>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "polar-3",
        "kind" -> "polar",
        "multiplicities" -> <|"1E1u" -> 2, "1E2u" -> 1, "1E3u" -> 1, "2E1u" -> 2, "2E2u" -> 1, "2E3u" -> 1, "Au" -> 2|>,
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
            "irrep" -> "Ag",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"0,3,1" -> Exp[2 Pi I/4], "1,2,1" -> 1, "2,1,1" -> Exp[2 Pi I/4], "3,0,1" -> 1|>,
              <|"0,1,3" -> Exp[2 Pi I/4], "1,0,3" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "0,3,1" -> -1 Exp[2 Pi I/4],
                "1,2,1" -> 1,
                "2,1,1" -> -1 Exp[2 Pi I/4],
                "3,0,1" -> 1
              |>,
              <|"0,1,3" -> -1 Exp[2 Pi I/4], "1,0,3" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"0,4,0" -> -1, "1,3,0" -> 2 Exp[2 Pi I/4], "3,1,0" -> 2 Exp[2 Pi I/4], "4,0,0" -> 1|>,
              <|"0,2,2" -> -1, "1,1,2" -> 2 Exp[2 Pi I/4], "2,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "0,4,0" -> -1,
                "1,3,0" -> -2 Exp[2 Pi I/4],
                "3,1,0" -> -2 Exp[2 Pi I/4],
                "4,0,0" -> 1
              |>,
              <|"0,2,2" -> -1, "1,1,2" -> -2 Exp[2 Pi I/4], "2,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "0,3,1" -> -1 Exp[2 Pi I/4],
                "1,2,1" -> -3,
                "2,1,1" -> 3 Exp[2 Pi I/4],
                "3,0,1" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"0,3,1" -> Exp[2 Pi I/4], "1,2,1" -> -3, "2,1,1" -> -3 Exp[2 Pi I/4], "3,0,1" -> 1|>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "0,4,0" -> 1,
                "1,3,0" -> -4 Exp[2 Pi I/4],
                "2,2,0" -> -6,
                "3,1,0" -> 4 Exp[2 Pi I/4],
                "4,0,0" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E4g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "0,4,0" -> 1,
                "1,3,0" -> 4 Exp[2 Pi I/4],
                "2,2,0" -> -6,
                "3,1,0" -> -4 Exp[2 Pi I/4],
                "4,0,0" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E4g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 15,
        "harmonic_dim" -> 9,
        "id" -> "polar-4",
        "kind" -> "polar",
        "multiplicities" -> <|
          "1E1g" -> 2,
          "1E2g" -> 2,
          "1E3g" -> 1,
          "1E4g" -> 1,
          "2E1g" -> 2,
          "2E2g" -> 2,
          "2E3g" -> 1,
          "2E4g" -> 1,
          "Ag" -> 3
        |>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,0" -> Exp[2 Pi I/4], "1,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,0" -> -1 Exp[2 Pi I/4], "1,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 3,
        "harmonic_dim" -> 3,
        "id" -> "axial-1",
        "kind" -> "axial",
        "multiplicities" -> <|"1E1g" -> 1, "2E1g" -> 1, "Ag" -> 1|>,
        "rank" -> 1
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,0" -> 1, "2,0,0" -> 1|>, <|"0,0,2" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "Au",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,1,1" -> Exp[2 Pi I/4], "1,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,1,1" -> -1 Exp[2 Pi I/4], "1,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "1,1,0" -> 2 Exp[2 Pi I/4], "2,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,0" -> -1, "1,1,0" -> -2 Exp[2 Pi I/4], "2,0,0" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 6,
        "harmonic_dim" -> 5,
        "id" -> "axial-2",
        "kind" -> "axial",
        "multiplicities" -> <|"1E1u" -> 1, "1E2u" -> 1, "2E1u" -> 1, "2E2u" -> 1, "Au" -> 2|>,
        "rank" -> 2
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {<|"0,2,1" -> 1, "2,0,1" -> 1|>, <|"0,0,3" -> 1|>},
            "dim" -> 2,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"0,3,0" -> Exp[2 Pi I/4], "1,2,0" -> 1, "2,1,0" -> Exp[2 Pi I/4], "3,0,0" -> 1|>,
              <|"0,1,2" -> Exp[2 Pi I/4], "1,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "0,3,0" -> -1 Exp[2 Pi I/4],
                "1,2,0" -> 1,
                "2,1,0" -> -1 Exp[2 Pi I/4],
                "3,0,0" -> 1
              |>,
              <|"0,1,2" -> -1 Exp[2 Pi I/4], "1,0,2" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "1,1,1" -> 2 Exp[2 Pi I/4], "2,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {<|"0,2,1" -> -1, "1,1,1" -> -2 Exp[2 Pi I/4], "2,0,1" -> 1|>},
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "0,3,0" -> -1 Exp[2 Pi I/4],
                "1,2,0" -> -3,
                "2,1,0" -> 3 Exp[2 Pi I/4],
                "3,0,0" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|"0,3,0" -> Exp[2 Pi I/4], "1,2,0" -> -3, "2,1,0" -> -3 Exp[2 Pi I/4], "3,0,0" -> 1|>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 10,
        "harmonic_dim" -> 7,
        "id" -> "axial-3",
        "kind" -> "axial",
        "multiplicities" -> <|"1E1g" -> 2, "1E2g" -> 1, "1E3g" -> 1, "2E1g" -> 2, "2E2g" -> 1, "2E3g" -> 1, "Ag" -> 2|>,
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
            "irrep" -> "Ag",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "25" -> -2 Exp[2 Pi I/4], "46" -> Exp[2 Pi I/4], "56" -> -1|>,
              <|"15" -> 2, "24" -> 2 Exp[2 Pi I/4], "46" -> 1, "56" -> Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 3,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "25" -> 2 Exp[2 Pi I/4], "46" -> -1 Exp[2 Pi I/4], "56" -> -1|>,
              <|"15" -> 2, "24" -> -2 Exp[2 Pi I/4], "46" -> 1, "56" -> -1 Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 3,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"11" -> 2, "16" -> Exp[2 Pi I/4], "22" -> -2, "26" -> Exp[2 Pi I/4]|>,
              <|"13" -> 1, "23" -> -1, "36" -> Exp[2 Pi I/4]|>,
              <|"44" -> 1, "45" -> -1 Exp[2 Pi I/4], "55" -> -1|>
            },
            "dim" -> 3,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|"11" -> 2, "16" -> -1 Exp[2 Pi I/4], "22" -> -2, "26" -> -1 Exp[2 Pi I/4]|>,
              <|"13" -> 1, "23" -> -1, "36" -> -1 Exp[2 Pi I/4]|>,
              <|"44" -> 1, "45" -> Exp[2 Pi I/4], "55" -> -1|>
            },
            "dim" -> 3,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 3
          |>,
          <|
            "basis" -> {
              <|
                "14" -> 1,
                "15" -> -1 Exp[2 Pi I/4],
                "24" -> -1,
                "25" -> Exp[2 Pi I/4],
                "46" -> Exp[2 Pi I/4],
                "56" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "14" -> 1,
                "15" -> Exp[2 Pi I/4],
                "24" -> -1,
                "25" -> -1 Exp[2 Pi I/4],
                "46" -> -1 Exp[2 Pi I/4],
                "56" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> Exp[2 Pi I/4],
                "22" -> 1,
                "26" -> -1 Exp[2 Pi I/4],
                "66" -> -1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E4g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> -1 Exp[2 Pi I/4],
                "22" -> 1,
                "26" -> Exp[2 Pi I/4],
                "66" -> -1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E4g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 21,
        "id" -> "elastic",
        "kind" -> "polar",
        "multiplicities" -> <|
          "1E1g" -> 3,
          "1E2g" -> 3,
          "1E3g" -> 1,
          "1E4g" -> 1,
          "2E1g" -> 3,
          "2E2g" -> 3,
          "2E3g" -> 1,
          "2E4g" -> 1,
          "Ag" -> 5
        |>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"14" -> 1, "25" -> -1|>,
              <|"15" -> 1, "24" -> 1|>,
              <|"31" -> 1, "32" -> 1|>,
              <|"33" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "Au",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "16" -> Exp[2 Pi I/4], "22" -> Exp[2 Pi I/4], "26" -> 1|>,
              <|"12" -> 1, "16" -> -1 Exp[2 Pi I/4], "21" -> Exp[2 Pi I/4], "26" -> -1|>,
              <|"13" -> 1, "23" -> Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1u",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "16" -> -1 Exp[2 Pi I/4], "22" -> -1 Exp[2 Pi I/4], "26" -> 1|>,
              <|"12" -> 1, "16" -> Exp[2 Pi I/4], "21" -> -1 Exp[2 Pi I/4], "26" -> -1|>,
              <|"13" -> 1, "23" -> -1 Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1u",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"14" -> 1, "15" -> -1 Exp[2 Pi I/4], "24" -> Exp[2 Pi I/4], "25" -> 1|>,
              <|"31" -> 1, "32" -> -1, "36" -> 2 Exp[2 Pi I/4]|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"14" -> 1, "15" -> Exp[2 Pi I/4], "24" -> -1 Exp[2 Pi I/4], "25" -> 1|>,
              <|"31" -> 1, "32" -> -1, "36" -> -2 Exp[2 Pi I/4]|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2u",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> 2 Exp[2 Pi I/4],
                "21" -> Exp[2 Pi I/4],
                "22" -> -1 Exp[2 Pi I/4],
                "26" -> -2
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3u",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> -2 Exp[2 Pi I/4],
                "21" -> -1 Exp[2 Pi I/4],
                "22" -> Exp[2 Pi I/4],
                "26" -> -2
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3u",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 18,
        "id" -> "piezoelectric",
        "kind" -> "polar",
        "multiplicities" -> <|"1E1u" -> 4, "1E2u" -> 2, "1E3u" -> 1, "2E1u" -> 4, "2E2u" -> 2, "2E3u" -> 1, "Au" -> 4|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"13" -> 1, "23" -> 1|>,
              <|"33" -> 1|>,
              <|"41" -> 1, "52" -> -1|>,
              <|"42" -> 1, "51" -> 1|>
            },
            "dim" -> 4,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> Exp[2 Pi I/4], "61" -> Exp[2 Pi I/4], "62" -> 1|>,
              <|"12" -> 1, "21" -> -1 Exp[2 Pi I/4], "61" -> -1, "62" -> Exp[2 Pi I/4]|>,
              <|"31" -> 1, "32" -> Exp[2 Pi I/4]|>,
              <|"43" -> 1, "53" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"11" -> 1, "22" -> -1 Exp[2 Pi I/4], "61" -> -1 Exp[2 Pi I/4], "62" -> 1|>,
              <|"12" -> 1, "21" -> Exp[2 Pi I/4], "61" -> -1, "62" -> -1 Exp[2 Pi I/4]|>,
              <|"31" -> 1, "32" -> -1 Exp[2 Pi I/4]|>,
              <|"43" -> 1, "53" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|"13" -> 1, "23" -> -1, "63" -> 2 Exp[2 Pi I/4]|>,
              <|"41" -> 1, "42" -> Exp[2 Pi I/4], "51" -> -1 Exp[2 Pi I/4], "52" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|"13" -> 1, "23" -> -1, "63" -> -2 Exp[2 Pi I/4]|>,
              <|"41" -> 1, "42" -> -1 Exp[2 Pi I/4], "51" -> Exp[2 Pi I/4], "52" -> 1|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> Exp[2 Pi I/4],
                "21" -> -1,
                "22" -> -1 Exp[2 Pi I/4],
                "61" -> 2 Exp[2 Pi I/4],
                "62" -> -2
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1 Exp[2 Pi I/4],
                "21" -> -1,
                "22" -> Exp[2 Pi I/4],
                "61" -> -2 Exp[2 Pi I/4],
                "62" -> -2
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 18,
        "id" -> "electrogyration",
        "kind" -> "axial",
        "multiplicities" -> <|"1E1g" -> 4, "1E2g" -> 2, "1E3g" -> 1, "2E1g" -> 4, "2E2g" -> 2, "2E3g" -> 1, "Ag" -> 4|>,
        "rank" -> 3
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"11" -> 2, "22" -> 2, "66" -> 1|>,
              <|"12" -> 2, "21" -> 2, "66" -> -1|>,
              <|"13" -> 1, "23" -> 1|>,
              <|"16" -> 1, "26" -> -1, "61" -> -1, "62" -> 1|>,
              <|"31" -> 1, "32" -> 1|>,
              <|"33" -> 1|>,
              <|"44" -> 1, "55" -> 1|>,
              <|"45" -> 1, "54" -> -1|>
            },
            "dim" -> 8,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 8
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "25" -> -2 Exp[2 Pi I/4], "64" -> Exp[2 Pi I/4], "65" -> -1|>,
              <|"15" -> 2, "24" -> 2 Exp[2 Pi I/4], "64" -> 1, "65" -> Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> -1 Exp[2 Pi I/4]|>,
              <|"41" -> 2, "46" -> Exp[2 Pi I/4], "52" -> -2 Exp[2 Pi I/4], "56" -> -1|>,
              <|"42" -> 2, "46" -> -1 Exp[2 Pi I/4], "51" -> -2 Exp[2 Pi I/4], "56" -> 1|>,
              <|"43" -> 1, "53" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 6,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {
              <|"14" -> 2, "25" -> 2 Exp[2 Pi I/4], "64" -> -1 Exp[2 Pi I/4], "65" -> -1|>,
              <|"15" -> 2, "24" -> -2 Exp[2 Pi I/4], "64" -> 1, "65" -> -1 Exp[2 Pi I/4]|>,
              <|"34" -> 1, "35" -> Exp[2 Pi I/4]|>,
              <|"41" -> 2, "46" -> -1 Exp[2 Pi I/4], "52" -> 2 Exp[2 Pi I/4], "56" -> -1|>,
              <|"42" -> 2, "46" -> Exp[2 Pi I/4], "51" -> 2 Exp[2 Pi I/4], "56" -> 1|>,
              <|"43" -> 1, "53" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 6,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 2,
                "16" -> Exp[2 Pi I/4],
                "22" -> -2,
                "26" -> Exp[2 Pi I/4],
                "61" -> Exp[2 Pi I/4],
                "62" -> Exp[2 Pi I/4]
              |>,
              <|
                "12" -> 2,
                "16" -> -1 Exp[2 Pi I/4],
                "21" -> -2,
                "26" -> -1 Exp[2 Pi I/4],
                "61" -> Exp[2 Pi I/4],
                "62" -> Exp[2 Pi I/4]
              |>,
              <|"13" -> 1, "23" -> -1, "63" -> Exp[2 Pi I/4]|>,
              <|"31" -> 1, "32" -> -1, "36" -> Exp[2 Pi I/4]|>,
              <|"44" -> 1, "45" -> -1 Exp[2 Pi I/4], "54" -> -1 Exp[2 Pi I/4], "55" -> -1|>
            },
            "dim" -> 5,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 2,
                "16" -> -1 Exp[2 Pi I/4],
                "22" -> -2,
                "26" -> -1 Exp[2 Pi I/4],
                "61" -> -1 Exp[2 Pi I/4],
                "62" -> -1 Exp[2 Pi I/4]
              |>,
              <|
                "12" -> 2,
                "16" -> Exp[2 Pi I/4],
                "21" -> -2,
                "26" -> Exp[2 Pi I/4],
                "61" -> -1 Exp[2 Pi I/4],
                "62" -> -1 Exp[2 Pi I/4]
              |>,
              <|"13" -> 1, "23" -> -1, "63" -> -1 Exp[2 Pi I/4]|>,
              <|"31" -> 1, "32" -> -1, "36" -> -1 Exp[2 Pi I/4]|>,
              <|"44" -> 1, "45" -> Exp[2 Pi I/4], "54" -> Exp[2 Pi I/4], "55" -> -1|>
            },
            "dim" -> 5,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|
                "14" -> 1,
                "15" -> -1 Exp[2 Pi I/4],
                "24" -> -1,
                "25" -> Exp[2 Pi I/4],
                "64" -> Exp[2 Pi I/4],
                "65" -> 1
              |>,
              <|
                "41" -> 1,
                "42" -> -1,
                "46" -> Exp[2 Pi I/4],
                "51" -> -1 Exp[2 Pi I/4],
                "52" -> Exp[2 Pi I/4],
                "56" -> 1
              |>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "14" -> 1,
                "15" -> Exp[2 Pi I/4],
                "24" -> -1,
                "25" -> -1 Exp[2 Pi I/4],
                "64" -> -1 Exp[2 Pi I/4],
                "65" -> 1
              |>,
              <|
                "41" -> 1,
                "42" -> -1,
                "46" -> -1 Exp[2 Pi I/4],
                "51" -> Exp[2 Pi I/4],
                "52" -> -1 Exp[2 Pi I/4],
                "56" -> 1
              |>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> Exp[2 Pi I/4],
                "21" -> -1,
                "22" -> 1,
                "26" -> -1 Exp[2 Pi I/4],
                "61" -> Exp[2 Pi I/4],
                "62" -> -1 Exp[2 Pi I/4],
                "66" -> -1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E4g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "11" -> 1,
                "12" -> -1,
                "16" -> -1 Exp[2 Pi I/4],
                "21" -> -1,
                "22" -> 1,
                "26" -> Exp[2 Pi I/4],
                "61" -> -1 Exp[2 Pi I/4],
                "62" -> Exp[2 Pi I/4],
                "66" -> -1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E4g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 36,
        "id" -> "photoelastic",
        "kind" -> "polar",
        "multiplicities" -> <|
          "1E1g" -> 6,
          "1E2g" -> 5,
          "1E3g" -> 2,
          "1E4g" -> 1,
          "2E1g" -> 6,
          "2E2g" -> 5,
          "2E3g" -> 2,
          "2E4g" -> 1,
          "Ag" -> 8
        |>,
        "rank" -> 4
      |>,
      <|
        "blocks" -> {
          <|
            "basis" -> {
              <|"1111" -> 3, "1122" -> 1, "2112" -> 1, "2222" -> 3|>,
              <|"1112" -> 1, "1222" -> 3, "2111" -> -3, "2122" -> -1|>,
              <|"1133" -> 1, "2233" -> 1|>,
              <|"1233" -> 1, "2133" -> -1|>,
              <|"3113" -> 1, "3223" -> 1|>,
              <|"3333" -> 1|>
            },
            "dim" -> 6,
            "field" -> "Q",
            "irrep" -> "Ag",
            "multiplicity" -> 6
          |>,
          <|
            "basis" -> {
              <|"1113" -> 1, "1223" -> 1, "2113" -> Exp[2 Pi I/4], "2223" -> Exp[2 Pi I/4]|>,
              <|"1123" -> 1, "1223" -> 2 Exp[2 Pi I/4], "2113" -> -2, "2123" -> -1 Exp[2 Pi I/4]|>,
              <|"1333" -> 1, "2333" -> Exp[2 Pi I/4]|>,
              <|"3111" -> 3, "3112" -> Exp[2 Pi I/4], "3122" -> 1, "3222" -> 3 Exp[2 Pi I/4]|>,
              <|"3133" -> 1, "3233" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 5,
            "field" -> "Q(zeta)",
            "irrep" -> "1E1g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|"1113" -> 1, "1223" -> 1, "2113" -> -1 Exp[2 Pi I/4], "2223" -> -1 Exp[2 Pi I/4]|>,
              <|"1123" -> 1, "1223" -> -2 Exp[2 Pi I/4], "2113" -> -2, "2123" -> Exp[2 Pi I/4]|>,
              <|"1333" -> 1, "2333" -> -1 Exp[2 Pi I/4]|>,
              <|"3111" -> 3, "3112" -> -1 Exp[2 Pi I/4], "3122" -> 1, "3222" -> -3 Exp[2 Pi I/4]|>,
              <|"3133" -> 1, "3233" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 5,
            "field" -> "Q(zeta)",
            "irrep" -> "2E1g",
            "multiplicity" -> 5
          |>,
          <|
            "basis" -> {
              <|
                "1111" -> 1,
                "1122" -> 1,
                "1222" -> 2 Exp[2 Pi I/4],
                "2111" -> 2 Exp[2 Pi I/4],
                "2112" -> -1,
                "2222" -> -1
              |>,
              <|
                "1112" -> 1,
                "1122" -> 2 Exp[2 Pi I/4],
                "1222" -> -3,
                "2111" -> -3,
                "2112" -> -2 Exp[2 Pi I/4],
                "2122" -> 1
              |>,
              <|"1133" -> 1, "1233" -> Exp[2 Pi I/4], "2133" -> Exp[2 Pi I/4], "2233" -> -1|>,
              <|"3113" -> 1, "3123" -> Exp[2 Pi I/4], "3223" -> -1|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "1E2g",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|
                "1111" -> 1,
                "1122" -> 1,
                "1222" -> -2 Exp[2 Pi I/4],
                "2111" -> -2 Exp[2 Pi I/4],
                "2112" -> -1,
                "2222" -> -1
              |>,
              <|
                "1112" -> 1,
                "1122" -> -2 Exp[2 Pi I/4],
                "1222" -> -3,
                "2111" -> -3,
                "2112" -> 2 Exp[2 Pi I/4],
                "2122" -> 1
              |>,
              <|"1133" -> 1, "1233" -> -1 Exp[2 Pi I/4], "2133" -> -1 Exp[2 Pi I/4], "2233" -> -1|>,
              <|"3113" -> 1, "3123" -> -1 Exp[2 Pi I/4], "3223" -> -1|>
            },
            "dim" -> 4,
            "field" -> "Q(zeta)",
            "irrep" -> "2E2g",
            "multiplicity" -> 4
          |>,
          <|
            "basis" -> {
              <|
                "1113" -> 1,
                "1123" -> Exp[2 Pi I/4],
                "1223" -> -1,
                "2113" -> Exp[2 Pi I/4],
                "2123" -> -1,
                "2223" -> -1 Exp[2 Pi I/4]
              |>,
              <|"3111" -> 1, "3112" -> Exp[2 Pi I/4], "3122" -> -1, "3222" -> -1 Exp[2 Pi I/4]|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "1E3g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "1113" -> 1,
                "1123" -> -1 Exp[2 Pi I/4],
                "1223" -> -1,
                "2113" -> -1 Exp[2 Pi I/4],
                "2123" -> -1,
                "2223" -> Exp[2 Pi I/4]
              |>,
              <|"3111" -> 1, "3112" -> -1 Exp[2 Pi I/4], "3122" -> -1, "3222" -> Exp[2 Pi I/4]|>
            },
            "dim" -> 2,
            "field" -> "Q(zeta)",
            "irrep" -> "2E3g",
            "multiplicity" -> 2
          |>,
          <|
            "basis" -> {
              <|
                "1111" -> 1,
                "1112" -> Exp[2 Pi I/4],
                "1122" -> -1,
                "1222" -> -1 Exp[2 Pi I/4],
                "2111" -> Exp[2 Pi I/4],
                "2112" -> -1,
                "2122" -> -1 Exp[2 Pi I/4],
                "2222" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "1E4g",
            "multiplicity" -> 1
          |>,
          <|
            "basis" -> {
              <|
                "1111" -> 1,
                "1112" -> -1 Exp[2 Pi I/4],
                "1122" -> -1,
                "1222" -> Exp[2 Pi I/4],
                "2111" -> -1 Exp[2 Pi I/4],
                "2112" -> -1,
                "2122" -> Exp[2 Pi I/4],
                "2222" -> 1
              |>
            },
            "dim" -> 1,
            "field" -> "Q(zeta)",
            "irrep" -> "2E4g",
            "multiplicity" -> 1
          |>
        },
        "dim" -> 30,
        "id" -> "third-harmonic",
        "kind" -> "polar",
        "multiplicities" -> <|
          "1E1g" -> 5,
          "1E2g" -> 4,
          "1E3g" -> 2,
          "1E4g" -> 1,
          "2E1g" -> 5,
          "2E2g" -> 4,
          "2E3g" -> 2,
          "2E4g" -> 1,
          "Ag" -> 6
        |>,
        "rank" -> 4
      |>,
      <|
        "dim" -> 81,
        "id" -> "general-4",
        "kind" -> "polar",
        "multiplicities" -> <|
          "1E1g" -> 16,
          "1E2g" -> 10,
          "1E3g" -> 4,
          "1E4g" -> 1,
          "2E1g" -> 16,
          "2E2g" -> 10,
          "2E3g" -> 4,
          "2E4g" -> 1,
          "Ag" -> 19
        |>,
        "rank" -> 4
      |>
    }
  |>,
  "character_table" -> <|
    "class_count" -> 24,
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
        "ambivalent" -> False,
        "angle" -> {1, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{12}",
        "element_order" -> 12,
        "id" -> "C12",
        "inverse_class" -> "C1211",
        "label" -> "C_12",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C6",
        "power_maps" -> <|"2" -> "C6", "3" -> "C4"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 6},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{6}",
        "element_order" -> 6,
        "id" -> "C6",
        "inverse_class" -> "C65",
        "label" -> "C_6",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "C2"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 4},
        "axis_order_n" -> 4,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{4}",
        "element_order" -> 4,
        "id" -> "C4",
        "inverse_class" -> "C43",
        "label" -> "C_4",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "3" -> "C43"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 3},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{3}",
        "element_order" -> 3,
        "id" -> "C3",
        "inverse_class" -> "C32",
        "label" -> "C_3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C32",
        "power_maps" -> <|"2" -> "C32", "3" -> "E"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {5, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{12}^{5}",
        "element_order" -> 12,
        "id" -> "C125",
        "inverse_class" -> "C127",
        "label" -> "C_12^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C65",
        "power_maps" -> <|"2" -> "C65", "3" -> "C4"|>,
        "size" -> 1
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
        "ambivalent" -> False,
        "angle" -> {7, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{12}^{7}",
        "element_order" -> 12,
        "id" -> "C127",
        "inverse_class" -> "C125",
        "label" -> "C_12^7",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C6",
        "power_maps" -> <|"2" -> "C6", "3" -> "C43"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {2, 3},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{3}^{2}",
        "element_order" -> 3,
        "id" -> "C32",
        "inverse_class" -> "C3",
        "label" -> "C_3^2",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "E"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {3, 4},
        "axis_order_n" -> 4,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{4}^{3}",
        "element_order" -> 4,
        "id" -> "C43",
        "inverse_class" -> "C4",
        "label" -> "C_4^3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "3" -> "C4"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {5, 6},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{6}^{5}",
        "element_order" -> 6,
        "id" -> "C65",
        "inverse_class" -> "C6",
        "label" -> "C_6^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C32",
        "power_maps" -> <|"2" -> "C32", "3" -> "C2"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {11, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> 1,
        "display" -> "C_{12}^{11}",
        "element_order" -> 12,
        "id" -> "C1211",
        "inverse_class" -> "C12",
        "label" -> "C_12^11",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C65",
        "power_maps" -> <|"2" -> "C65", "3" -> "C43"|>,
        "size" -> 1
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
        "ambivalent" -> False,
        "angle" -> {1, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{12}",
        "element_order" -> 12,
        "id" -> "S12",
        "inverse_class" -> "S1211",
        "label" -> "S_12",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C6",
        "power_maps" -> <|"2" -> "C6", "3" -> "S4"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 6},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{6}",
        "element_order" -> 6,
        "id" -> "S6",
        "inverse_class" -> "S65",
        "label" -> "S_6",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "i"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 4},
        "axis_order_n" -> 4,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{4}",
        "element_order" -> 4,
        "id" -> "S4",
        "inverse_class" -> "S43",
        "label" -> "S_4",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "3" -> "S43"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {1, 3},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{3}",
        "element_order" -> 6,
        "id" -> "S3",
        "inverse_class" -> "S35",
        "label" -> "S_3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C32",
        "power_maps" -> <|"2" -> "C32", "3" -> "sh"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {5, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{12}^{5}",
        "element_order" -> 12,
        "id" -> "S125",
        "inverse_class" -> "S127",
        "label" -> "S_12^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C65",
        "power_maps" -> <|"2" -> "C65", "3" -> "S4"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {7, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{12}^{7}",
        "element_order" -> 12,
        "id" -> "S127",
        "inverse_class" -> "S125",
        "label" -> "S_12^7",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C6",
        "power_maps" -> <|"2" -> "C6", "3" -> "S43"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {2, 3},
        "axis_order_n" -> 6,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{3}^{5}",
        "element_order" -> 6,
        "id" -> "S35",
        "inverse_class" -> "S3",
        "label" -> "S_3^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "sh"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {3, 4},
        "axis_order_n" -> 4,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{4}^{3}",
        "element_order" -> 4,
        "id" -> "S43",
        "inverse_class" -> "S4",
        "label" -> "S_4^3",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "3" -> "S4"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {5, 6},
        "axis_order_n" -> 3,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{6}^{5}",
        "element_order" -> 6,
        "id" -> "S65",
        "inverse_class" -> "S6",
        "label" -> "S_6^5",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C32",
        "power_maps" -> <|"2" -> "C32", "3" -> "i"|>,
        "size" -> 1
      |>,
      <|
        "ambivalent" -> False,
        "angle" -> {11, 12},
        "axis_order_n" -> 12,
        "axis_type" -> "principal",
        "centralizer_order" -> 24,
        "det" -> -1,
        "display" -> "S_{12}^{11}",
        "element_order" -> 12,
        "id" -> "S1211",
        "inverse_class" -> "S12",
        "label" -> "S_12^11",
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "power_map" -> "C65",
        "power_maps" -> <|"2" -> "C65", "3" -> "S43"|>,
        "size" -> 1
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_g",
        "frobenius_schur" -> 1,
        "id" -> "Ag",
        "image" -> "C_1",
        "kernel" -> "n15",
        "label" -> "A_g",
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
        "mulliken" -> "A_g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_g",
        "frobenius_schur" -> 1,
        "id" -> "Bg",
        "image" -> "C_2",
        "kernel" -> "n13",
        "label" -> "B_g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_g",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1,
          -1 Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          1,
          -1,
          -1 Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        "conjugate_of" -> "2E1g",
        "dim" -> 1,
        "display" -> "{}^{1}E_{1g}",
        "frobenius_schur" -> 0,
        "id" -> "1E1g",
        "image" -> "C_12",
        "kernel" -> "n02",
        "label" -> "1E_1g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_1g",
        "pair_label" -> "E_1g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          -1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          1,
          -1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12]
        },
        "conjugate_of" -> "1E1g",
        "dim" -> 1,
        "display" -> "{}^{2}E_{1g}",
        "frobenius_schur" -> 0,
        "id" -> "2E1g",
        "image" -> "C_12",
        "kernel" -> "n02",
        "label" -> "2E_1g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{-1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{1}},
            {{-1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_1g",
        "pair_label" -> "E_1g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          1,
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3]
        },
        "conjugate_of" -> "2E2g",
        "dim" -> 1,
        "display" -> "{}^{1}E_{2g}",
        "frobenius_schur" -> 0,
        "id" -> "1E2g",
        "image" -> "C_6",
        "kernel" -> "n06",
        "label" -> "1E_2g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{1}},
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_2g",
        "pair_label" -> "E_2g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          1,
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3])
        },
        "conjugate_of" -> "1E2g",
        "dim" -> 1,
        "display" -> "{}^{2}E_{2g}",
        "frobenius_schur" -> 0,
        "id" -> "2E2g",
        "image" -> "C_6",
        "kernel" -> "n06",
        "label" -> "2E_2g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{1}},
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_2g",
        "pair_label" -> "E_2g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4]
        },
        "conjugate_of" -> "2E3g",
        "dim" -> 1,
        "display" -> "{}^{1}E_{3g}",
        "frobenius_schur" -> 0,
        "id" -> "1E3g",
        "image" -> "C_4",
        "kernel" -> "n09",
        "label" -> "1E_3g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_3g",
        "pair_label" -> "E_3g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4]
        },
        "conjugate_of" -> "1E3g",
        "dim" -> 1,
        "display" -> "{}^{2}E_{3g}",
        "frobenius_schur" -> 0,
        "id" -> "2E3g",
        "image" -> "C_4",
        "kernel" -> "n09",
        "label" -> "2E_3g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_3g",
        "pair_label" -> "E_3g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3])
        },
        "conjugate_of" -> "2E4g",
        "dim" -> 1,
        "display" -> "{}^{1}E_{4g}",
        "frobenius_schur" -> 0,
        "id" -> "1E4g",
        "image" -> "C_3",
        "kernel" -> "n11",
        "label" -> "1E_4g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_4g",
        "pair_label" -> "E_4g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3]
        },
        "conjugate_of" -> "1E4g",
        "dim" -> 1,
        "display" -> "{}^{2}E_{4g}",
        "frobenius_schur" -> 0,
        "id" -> "2E4g",
        "image" -> "C_3",
        "kernel" -> "n11",
        "label" -> "2E_4g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_4g",
        "pair_label" -> "E_4g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          -1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          1,
          -1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/12]
        },
        "conjugate_of" -> "2E5g",
        "dim" -> 1,
        "display" -> "{}^{1}E_{5g}",
        "frobenius_schur" -> 0,
        "id" -> "1E5g",
        "image" -> "C_12",
        "kernel" -> "n02",
        "label" -> "1E_5g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{-1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{1}},
            {{-1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_5g",
        "pair_label" -> "E_5g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1,
          Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          1,
          -1,
          Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        "conjugate_of" -> "1E5g",
        "dim" -> 1,
        "display" -> "{}^{2}E_{5g}",
        "frobenius_schur" -> 0,
        "id" -> "2E5g",
        "image" -> "C_12",
        "kernel" -> "n02",
        "label" -> "2E_5g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1}},
            {{Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_5g",
        "pair_label" -> "E_5g"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "A_u",
        "frobenius_schur" -> 1,
        "id" -> "Au",
        "image" -> "C_2",
        "kernel" -> "n12",
        "label" -> "A_u",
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
        "mulliken" -> "A_u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 1, -1, 1},
        "conjugate_of" -> Null,
        "dim" -> 1,
        "display" -> "B_u",
        "frobenius_schur" -> 1,
        "id" -> "Bu",
        "image" -> "C_2",
        "kernel" -> "n14",
        "label" -> "B_u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "B_u",
        "pair_label" -> Null
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1,
          -1 Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1,
          1,
          Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])
        },
        "conjugate_of" -> "2E1u",
        "dim" -> 1,
        "display" -> "{}^{1}E_{1u}",
        "frobenius_schur" -> 0,
        "id" -> "1E1u",
        "image" -> "C_12",
        "kernel" -> "n03",
        "label" -> "1E_1u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_1u",
        "pair_label" -> "E_1u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          -1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          -1,
          1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/12]
        },
        "conjugate_of" -> "1E1u",
        "dim" -> 1,
        "display" -> "{}^{2}E_{1u}",
        "frobenius_schur" -> 0,
        "id" -> "2E1u",
        "image" -> "C_12",
        "kernel" -> "n03",
        "label" -> "2E_1u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{-1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{-1}},
            {{1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_1u",
        "pair_label" -> "E_1u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          -1,
          -1,
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          1,
          (1 + Exp[2 Pi I/3]),
          Exp[2 Pi I/3]
        },
        "conjugate_of" -> "2E2u",
        "dim" -> 1,
        "display" -> "{}^{1}E_{2u}",
        "frobenius_schur" -> 0,
        "id" -> "1E2u",
        "image" -> "C_6",
        "kernel" -> "n07",
        "label" -> "1E_2u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1}},
            {{-1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_2u",
        "pair_label" -> "E_2u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1,
          -1,
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          1,
          -1 Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3])
        },
        "conjugate_of" -> "1E2u",
        "dim" -> 1,
        "display" -> "{}^{2}E_{2u}",
        "frobenius_schur" -> 0,
        "id" -> "2E2u",
        "image" -> "C_6",
        "kernel" -> "n07",
        "label" -> "2E_2u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1}},
            {{-1}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_2u",
        "pair_label" -> "E_2u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          Exp[2 Pi I/4],
          -1,
          -1 Exp[2 Pi I/4]
        },
        "conjugate_of" -> "2E3u",
        "dim" -> 1,
        "display" -> "{}^{1}E_{3u}",
        "frobenius_schur" -> 0,
        "id" -> "1E3u",
        "image" -> "C_4",
        "kernel" -> "n10",
        "label" -> "1E_3u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_3u",
        "pair_label" -> "E_3u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1 Exp[2 Pi I/4],
          -1,
          Exp[2 Pi I/4]
        },
        "conjugate_of" -> "1E3u",
        "dim" -> 1,
        "display" -> "{}^{2}E_{3u}",
        "frobenius_schur" -> 0,
        "id" -> "2E3u",
        "image" -> "C_4",
        "kernel" -> "n10",
        "label" -> "2E_3u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_3u",
        "pair_label" -> "E_3u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          1,
          Exp[2 Pi I/3],
          (-1 + -1 Exp[2 Pi I/3]),
          -1,
          -1,
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1,
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1,
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3])
        },
        "conjugate_of" -> "2E4u",
        "dim" -> 1,
        "display" -> "{}^{1}E_{4u}",
        "frobenius_schur" -> 0,
        "id" -> "1E4u",
        "image" -> "C_6",
        "kernel" -> "n05",
        "label" -> "1E_4u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{1}},
            {{Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{-1}},
            {{-1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_4u",
        "pair_label" -> "E_4u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          1,
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/3],
          -1,
          -1,
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          -1,
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3],
          -1,
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/3]
        },
        "conjugate_of" -> "1E4u",
        "dim" -> 1,
        "display" -> "{}^{2}E_{4u}",
        "frobenius_schur" -> 0,
        "id" -> "2E4u",
        "image" -> "C_6",
        "kernel" -> "n05",
        "label" -> "2E_4u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{1}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3]}},
            {{-1}},
            {{-1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}},
            {{-1}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_4u",
        "pair_label" -> "E_4u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          -1,
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12],
          -1,
          1,
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1 Exp[2 Pi I/3],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/12],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/3],
          -1 Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/12]
        },
        "conjugate_of" -> "2E5u",
        "dim" -> 1,
        "display" -> "{}^{1}E_{5u}",
        "frobenius_schur" -> 0,
        "id" -> "1E5u",
        "image" -> "C_12",
        "kernel" -> "n03",
        "label" -> "1E_5u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{-1}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}},
            {{-1}},
            {{1}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/12]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_5u",
        "pair_label" -> "E_5u"
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1 Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          -1,
          Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          -1,
          1,
          -1 Exp[2 Pi I/12],
          (1 + Exp[2 Pi I/3]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/3],
          (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          Exp[2 Pi I/12],
          (-1 + -1 Exp[2 Pi I/3]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/3],
          (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])
        },
        "conjugate_of" -> "1E5u",
        "dim" -> 1,
        "display" -> "{}^{2}E_{5u}",
        "frobenius_schur" -> 0,
        "id" -> "2E5u",
        "image" -> "C_12",
        "kernel" -> "n03",
        "label" -> "2E_5u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1}},
            {{Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/12]}},
            {{(1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/3]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12]}},
            {{(-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_5u",
        "pair_label" -> "E_5u"
      |>
    }
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "Ag",
      "Bg",
      "1E1g",
      "2E1g",
      "1E2g",
      "2E2g",
      "1E3g",
      "2E3g",
      "1E4g",
      "2E4g",
      "1E5g",
      "2E5g",
      "Au",
      "Bu",
      "1E1u",
      "2E1u",
      "1E2u",
      "2E2u",
      "1E3u",
      "2E3u",
      "1E4u",
      "2E4u",
      "1E5u",
      "2E5u"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "Ag",
        "b" -> "Ag",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Bg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "Bg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E2g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E4g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E5g",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Au",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2u",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "Au",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "Bu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E1u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E2u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E3u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Bg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E4u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5u",
        "b" -> "1E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ag",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5u",
        "b" -> "2E5u",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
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
        "angle" -> {1, 12},
        "class_id" -> "C12",
        "class_label" -> "C_12",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 12}|>
        |>,
        "index" -> 1,
        "inverse" -> 11,
        "matrix" -> {
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_12^+",
          "root" -> "C_12",
          "sense" -> "+"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_12"
      |>,
      <|
        "angle" -> {1, 6},
        "class_id" -> "C6",
        "class_label" -> "C_6",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 2,
        "inverse" -> 10,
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
        "angle" -> {1, 4},
        "class_id" -> "C4",
        "class_label" -> "C_4",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 4}|>
        |>,
        "index" -> 3,
        "inverse" -> 9,
        "matrix" -> {{0, 1, 0}, {-1, 0, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_4^+",
          "root" -> "C_4",
          "sense" -> "+"
        |>,
        "order" -> 4,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_4"
      |>,
      <|
        "angle" -> {1, 3},
        "class_id" -> "C3",
        "class_label" -> "C_3",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 4,
        "inverse" -> 8,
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
        "angle" -> {5, 12},
        "class_id" -> "C125",
        "class_label" -> "C_12^5",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {5, 12}|>
        |>,
        "index" -> 5,
        "inverse" -> 7,
        "matrix" -> {
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_12^5+",
          "root" -> "C_12^5",
          "sense" -> "+"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_12^5"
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
        "index" -> 6,
        "inverse" -> 6,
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
        "angle" -> {7, 12},
        "class_id" -> "C127",
        "class_label" -> "C_12^7",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-5, 12}|>
        |>,
        "index" -> 7,
        "inverse" -> 5,
        "matrix" -> {
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_12^7-",
          "root" -> "C_12^7",
          "sense" -> "-"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_12^7"
      |>,
      <|
        "angle" -> {2, 3},
        "class_id" -> "C32",
        "class_label" -> "C_3^2",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 8,
        "inverse" -> 4,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_3^2-",
          "root" -> "C_3^2",
          "sense" -> "-"
        |>,
        "order" -> 3,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_3^2"
      |>,
      <|
        "angle" -> {3, 4},
        "class_id" -> "C43",
        "class_label" -> "C_4^3",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 4}|>
        |>,
        "index" -> 9,
        "inverse" -> 3,
        "matrix" -> {{0, -1, 0}, {1, 0, 0}, {0, 0, 1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_4^3-",
          "root" -> "C_4^3",
          "sense" -> "-"
        |>,
        "order" -> 4,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_4^3"
      |>,
      <|
        "angle" -> {5, 6},
        "class_id" -> "C65",
        "class_label" -> "C_6^5",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 10,
        "inverse" -> 2,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_6^5-",
          "root" -> "C_6^5",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_6^5"
      |>,
      <|
        "angle" -> {11, 12},
        "class_id" -> "C1211",
        "class_label" -> "C_12^11",
        "det" -> 1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 12}|>
        |>,
        "index" -> 11,
        "inverse" -> 1,
        "matrix" -> {
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, 1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "C_12^11-",
          "root" -> "C_12^11",
          "sense" -> "-"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "C_12^11"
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
        "angle" -> {1, 12},
        "class_id" -> "S12",
        "class_label" -> "S_12",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-5, 12}|>
        |>,
        "index" -> 14,
        "inverse" -> 23,
        "matrix" -> {
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {(-1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_12^+",
          "root" -> "S_12",
          "sense" -> "+"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_12"
      |>,
      <|
        "angle" -> {1, 6},
        "class_id" -> "S6",
        "class_label" -> "S_6",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 3}|>
        |>,
        "index" -> 15,
        "inverse" -> 22,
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
        "angle" -> {1, 4},
        "class_id" -> "S4",
        "class_label" -> "S_4",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 4}|>
        |>,
        "index" -> 16,
        "inverse" -> 21,
        "matrix" -> {{0, 1, 0}, {-1, 0, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_4^+",
          "root" -> "S_4",
          "sense" -> "+"
        |>,
        "order" -> 4,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_4"
      |>,
      <|
        "angle" -> {1, 3},
        "class_id" -> "S3",
        "class_label" -> "S_3",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 6}|>
        |>,
        "index" -> 17,
        "inverse" -> 20,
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
        "angle" -> {5, 12},
        "class_id" -> "S125",
        "class_label" -> "S_12^5",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {-1, 12}|>
        |>,
        "index" -> 18,
        "inverse" -> 19,
        "matrix" -> {
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_12^5+",
          "root" -> "S_12^5",
          "sense" -> "+"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_12^5"
      |>,
      <|
        "angle" -> {7, 12},
        "class_id" -> "S127",
        "class_label" -> "S_12^7",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 12}|>
        |>,
        "index" -> 19,
        "inverse" -> 18,
        "matrix" -> {
          {(-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_12^7-",
          "root" -> "S_12^7",
          "sense" -> "-"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_12^7"
      |>,
      <|
        "angle" -> {2, 3},
        "class_id" -> "S35",
        "class_label" -> "S_3^5",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 6}|>
        |>,
        "index" -> 20,
        "inverse" -> 17,
        "matrix" -> {
          {(-1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_3^5-",
          "root" -> "S_3^5",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_3^5"
      |>,
      <|
        "angle" -> {3, 4},
        "class_id" -> "S43",
        "class_label" -> "S_4^3",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 4}|>
        |>,
        "index" -> 21,
        "inverse" -> 16,
        "matrix" -> {{0, -1, 0}, {1, 0, 0}, {0, 0, -1}},
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_4^3-",
          "root" -> "S_4^3",
          "sense" -> "-"
        |>,
        "order" -> 4,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_4^3"
      |>,
      <|
        "angle" -> {5, 6},
        "class_id" -> "S65",
        "class_label" -> "S_6^5",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {1, 3}|>
        |>,
        "index" -> 22,
        "inverse" -> 15,
        "matrix" -> {
          {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_6^5-",
          "root" -> "S_6^5",
          "sense" -> "-"
        |>,
        "order" -> 6,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_6^5"
      |>,
      <|
        "angle" -> {11, 12},
        "class_id" -> "S1211",
        "class_label" -> "S_12^11",
        "det" -> -1,
        "euler" -> <|
          "alpha" -> <|"turn" -> {0, 1}|>,
          "beta" -> <|"turn" -> {0, 1}|>,
          "gamma" -> <|"turn" -> {5, 12}|>
        |>,
        "index" -> 23,
        "inverse" -> 14,
        "matrix" -> {
          {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
          {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
          {0, 0, -1}
        },
        "operation" -> <|
          "axis_count" -> 1,
          "axis_index" -> 1,
          "name" -> "S_12^11-",
          "root" -> "S_12^11",
          "sense" -> "-"
        |>,
        "order" -> 12,
        "pole" -> <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
        "symbol" -> "S_12^11"
      |>
    },
    "multiplication_table" -> {
      {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
      {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 19, 14, 15, 16, 17, 18, 12, 20, 21, 22, 23, 13},
      {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 20, 15, 16, 17, 18, 12, 19, 21, 22, 23, 13, 14},
      {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 21, 16, 17, 18, 12, 19, 20, 22, 23, 13, 14, 15},
      {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 22, 17, 18, 12, 19, 20, 21, 23, 13, 14, 15, 16},
      {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 23, 18, 12, 19, 20, 21, 22, 13, 14, 15, 16, 17},
      {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 13, 12, 19, 20, 21, 22, 23, 14, 15, 16, 17, 18},
      {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 14, 19, 20, 21, 22, 23, 13, 15, 16, 17, 18, 12},
      {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 15, 20, 21, 22, 23, 13, 14, 16, 17, 18, 12, 19},
      {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 21, 22, 23, 13, 14, 15, 17, 18, 12, 19, 20},
      {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 22, 23, 13, 14, 15, 16, 18, 12, 19, 20, 21},
      {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18, 23, 13, 14, 15, 16, 17, 12, 19, 20, 21, 22},
      {12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 0, 6, 7, 8, 9, 10, 11, 1, 2, 3, 4, 5},
      {13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 6, 0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11},
      {14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 7, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 0},
      {15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 8, 2, 3, 4, 5, 6, 7, 9, 10, 11, 0, 1},
      {16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 9, 3, 4, 5, 6, 7, 8, 10, 11, 0, 1, 2},
      {17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 10, 4, 5, 6, 7, 8, 9, 11, 0, 1, 2, 3},
      {18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 11, 5, 6, 7, 8, 9, 10, 0, 1, 2, 3, 4},
      {19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 1, 7, 8, 9, 10, 11, 0, 2, 3, 4, 5, 6},
      {20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 2, 8, 9, 10, 11, 0, 1, 3, 4, 5, 6, 7},
      {21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 3, 9, 10, 11, 0, 1, 2, 4, 5, 6, 7, 8},
      {22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 4, 10, 11, 0, 1, 2, 3, 5, 6, 7, 8, 9},
      {23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 5, 11, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10}
    }
  |>,
  "fundamental_domain" -> <|
    "cell" -> <|
      "facets" -> {
        <|
          "angle" -> {1, 12},
          "distance" -> (-2 + 2 Exp[2 Pi I/24] + -2 Exp[2 Pi I 2/24] + 2 Exp[2 Pi I 3/24] + Exp[2 Pi I 6/24] + -2 Exp[2 Pi I 7/24]),
          "element" -> 1,
          "inverse" -> 11,
          "unit_axis" -> {0, 0, 1}
        |>
      },
      "shape" -> "slab",
      "vertices" -> {}
    |>,
    "components" -> {"proper"},
    "harmonics" -> <|
      "blocks" -> "rotation/C12h#/subduction_basis",
      "count" -> {
        <|"J" -> 0, "harmonics" -> 1, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 0, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 1, "harmonics" -> 3, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 1, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 2, "harmonics" -> 5, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 2, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 3, "harmonics" -> 7, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 3, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 4, "harmonics" -> 9, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 4, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 5, "harmonics" -> 11, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 5, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 6, "harmonics" -> 13, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 6, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 7, "harmonics" -> 15, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 7, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 8, "harmonics" -> 17, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 8, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 9, "harmonics" -> 19, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 9, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>,
        <|"J" -> 10, "harmonics" -> 21, "invariants" -> 1, "p" -> 1|>,
        <|"J" -> 10, "harmonics" -> 0, "invariants" -> 0, "p" -> -1|>
      },
      "determinant" -> "Au",
      "euler" -> "rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler",
      "generating_function" -> <|
        "denominator" -> {2, 2, 12, 12},
        "numerators" -> {
          <|
            "coefficients" -> {1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 48, 0, -48, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, -3},
            "irrep_id" -> "Ag",
            "parity" -> "(-1)^J"
          |>,
          <|
            "coefficients" -> {0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 48, 0, -48, 0, 0, 0, 0, 0, 0, 0, 0, 0, -3, 0, -1},
            "irrep_id" -> "Au",
            "parity" -> "-(-1)^J"
          |>
        }
      |>,
      "norm" -> <|
        "divisor" -> <|"coefficient" -> 2, "constant" -> 1, "index_symbol" -> "J"|>,
        "rule" -> "the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)",
        "volume" -> "rotation/C12h#/fundamental_domain/volumes/domain"
      |>,
      "rule" -> "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
      "trivial" -> "Ag"
    |>,
    "space" -> <|"lens" -> {24, 1}, "name" -> "lens space"|>,
    "volumes" -> <|
      "cell" -> <|"coefficient" -> {2, 3}, "dimension" -> 3, "pi_power" -> 2|>,
      "domain" -> <|"coefficient" -> {2, 3}, "dimension" -> 3, "pi_power" -> 2|>,
      "group" -> <|"coefficient" -> {24, 1}, "dimension" -> 0, "pi_power" -> 0|>,
      "o3" -> <|"coefficient" -> {16, 1}, "dimension" -> 3, "pi_power" -> 2|>
    |>
  |>,
  "fusion" -> <|
    "identity" -> "Ag",
    "irreps" -> {
      "Ag",
      "Bg",
      "1E1g",
      "2E1g",
      "1E2g",
      "2E2g",
      "1E3g",
      "2E3g",
      "1E4g",
      "2E4g",
      "1E5g",
      "2E5g",
      "Au",
      "Bu",
      "1E1u",
      "2E1u",
      "1E2u",
      "2E2u",
      "1E3u",
      "2E3u",
      "1E4u",
      "2E4u",
      "1E5u",
      "2E5u"
    },
    "kind" -> "table",
    "n_irreps" -> 24,
    "products" -> {
      <|
        "a" -> "Ag",
        "antisymmetric" -> {},
        "b" -> "Ag",
        "diagonal" -> True,
        "display" -> "A_g",
        "symmetric" -> {<|"irrep" -> "Ag", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Bg",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E1g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E2g",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E2g",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "antisymmetric" -> {},
        "b" -> "Bg",
        "diagonal" -> True,
        "display" -> "A_g",
        "symmetric" -> {<|"irrep" -> "Ag", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E2g",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E2g",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "antisymmetric" -> {},
        "b" -> "1E1g",
        "diagonal" -> True,
        "display" -> "1E_2g",
        "symmetric" -> {<|"irrep" -> "1E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1g",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E2g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E2g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "antisymmetric" -> {},
        "b" -> "2E1g",
        "diagonal" -> True,
        "display" -> "2E_2g",
        "symmetric" -> {<|"irrep" -> "2E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E2g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E2g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "antisymmetric" -> {},
        "b" -> "1E2g",
        "diagonal" -> True,
        "display" -> "1E_4g",
        "symmetric" -> {<|"irrep" -> "1E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E2g",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "antisymmetric" -> {},
        "b" -> "2E2g",
        "diagonal" -> True,
        "display" -> "2E_4g",
        "symmetric" -> {<|"irrep" -> "2E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "antisymmetric" -> {},
        "b" -> "1E3g",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3g",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "antisymmetric" -> {},
        "b" -> "2E3g",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E4g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "antisymmetric" -> {},
        "b" -> "1E4g",
        "diagonal" -> True,
        "display" -> "2E_4g",
        "symmetric" -> {<|"irrep" -> "2E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E4g",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "antisymmetric" -> {},
        "b" -> "2E4g",
        "diagonal" -> True,
        "display" -> "1E_4g",
        "symmetric" -> {<|"irrep" -> "1E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5g",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "antisymmetric" -> {},
        "b" -> "1E5g",
        "diagonal" -> True,
        "display" -> "2E_2g",
        "symmetric" -> {<|"irrep" -> "2E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E5g",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "antisymmetric" -> {},
        "b" -> "2E5g",
        "diagonal" -> True,
        "display" -> "1E_2g",
        "symmetric" -> {<|"irrep" -> "1E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "Au",
        "diagonal" -> False,
        "display" -> "2E_5u",
        "terms" -> {<|"irrep" -> "2E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_5u",
        "terms" -> {<|"irrep" -> "1E5u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5g",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "antisymmetric" -> {},
        "b" -> "Au",
        "diagonal" -> True,
        "display" -> "A_g",
        "symmetric" -> {<|"irrep" -> "Ag", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "Bu",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "antisymmetric" -> {},
        "b" -> "Bu",
        "diagonal" -> True,
        "display" -> "A_g",
        "symmetric" -> {<|"irrep" -> "Ag", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E1u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "antisymmetric" -> {},
        "b" -> "1E1u",
        "diagonal" -> True,
        "display" -> "1E_2g",
        "symmetric" -> {<|"irrep" -> "1E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1u",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "antisymmetric" -> {},
        "b" -> "2E1u",
        "diagonal" -> True,
        "display" -> "2E_2g",
        "symmetric" -> {<|"irrep" -> "2E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E2u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "antisymmetric" -> {},
        "b" -> "1E2u",
        "diagonal" -> True,
        "display" -> "1E_4g",
        "symmetric" -> {<|"irrep" -> "1E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E2u",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "antisymmetric" -> {},
        "b" -> "2E2u",
        "diagonal" -> True,
        "display" -> "2E_4g",
        "symmetric" -> {<|"irrep" -> "2E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "antisymmetric" -> {},
        "b" -> "1E3u",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E3u",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "2E_5g",
        "terms" -> {<|"irrep" -> "2E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "antisymmetric" -> {},
        "b" -> "2E3u",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E4u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "1E_5g",
        "terms" -> {<|"irrep" -> "1E5g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "antisymmetric" -> {},
        "b" -> "1E4u",
        "diagonal" -> True,
        "display" -> "2E_4g",
        "symmetric" -> {<|"irrep" -> "2E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E4u",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "antisymmetric" -> {},
        "b" -> "2E4u",
        "diagonal" -> True,
        "display" -> "1E_4g",
        "symmetric" -> {<|"irrep" -> "1E4g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E5u",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5u",
        "antisymmetric" -> {},
        "b" -> "1E5u",
        "diagonal" -> True,
        "display" -> "2E_2g",
        "symmetric" -> {<|"irrep" -> "2E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5u",
        "b" -> "2E5u",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5u",
        "antisymmetric" -> {},
        "b" -> "2E5u",
        "diagonal" -> True,
        "display" -> "1E_2g",
        "symmetric" -> {<|"irrep" -> "1E2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>
    }
  |>,
  "group" -> <|
    "abstract_type" -> "Z_12 x Z_2",
    "allowed_properties" -> {
      <|
        "jahn" -> "eV",
        "properties" -> {
          "ferroaxial order",
          "the antisymmetric parts of the Seebeck and Peltier tensors"
        },
        "spaces" -> {"axial-1"}
      |>,
      <|
        "jahn" -> "e[V2]V",
        "properties" -> {"electrogyration"},
        "spaces" -> {"electrogyration"}
      |>,
      <|
        "jahn" -> "eV[V2]",
        "properties" -> {"the imaginary part of second-harmonic generation by a magnetic dipole"},
        "spaces" -> {"piezoelectric"}
      |>,
      <|
        "jahn" -> "e[V3]",
        "properties" -> {
          "the imaginary part of the second-order susceptibility of a magnetic dipole without dispersion"
        },
        "spaces" -> {"axial-3"}
      |>
    },
    "alternative_names" -> {},
    "altmann_T" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"C12", "C125", "C127", "C1211", "S12", "S125", "S127", "S1211"},
        {"C6", "C65"},
        {"C4", "C43", "S4", "S43"},
        {"C3", "C32"},
        {"C2"},
        {"i", "sh"},
        {"S6", "S3", "S35", "S65"}
      },
      "induced_class_orbits" -> {
        {"E"},
        {"C12", "C1211"},
        {"C6", "C65"},
        {"C4", "C43"},
        {"C3", "C32"},
        {"C125", "C127"},
        {"C2"},
        {"i"},
        {"sh"},
        {"S12", "S1211"},
        {"S6", "S65"},
        {"S4", "S43"},
        {"S3", "S35"},
        {"S125", "S127"}
      },
      "induced_irrep_orbits" -> {
        {"Ag"},
        {"Bg"},
        {"1E1g", "2E1g"},
        {"1E2g", "2E2g"},
        {"1E3g", "2E3g"},
        {"1E4g", "2E4g"},
        {"1E5g", "2E5g"},
        {"Au"},
        {"Bu"},
        {"1E1u", "2E1u"},
        {"1E2u", "2E2u"},
        {"1E3u", "2E3u"},
        {"1E4u", "2E4u"},
        {"1E5u", "2E5u"}
      },
      "induced_order" -> 2,
      "inner_order" -> 1,
      "irrep_orbits" -> {
        {"Ag"},
        {"Bg"},
        {"1E1g", "2E1g", "1E5g", "2E5g", "1E1u", "2E1u", "1E5u", "2E5u"},
        {"1E2g", "2E2g"},
        {"1E3g", "2E3g", "1E3u", "2E3u"},
        {"1E4g", "2E4g"},
        {"Au", "Bu"},
        {"1E2u", "2E2u", "1E4u", "2E4u"}
      },
      "order" -> 16,
      "outer_order" -> 16
    |>,
    "center" -> <|
      "index" -> 1,
      "node" -> "n15",
      "o3_class" -> "C12h",
      "order" -> 24,
      "schoenflies" -> "C_12h"
    |>,
    "centralizer" -> <|"normalizer_index" -> 2, "schoenflies" -> "C_infh"|>,
    "commutator_subgroup" -> <|
      "index" -> 24,
      "node" -> "n00",
      "o3_class" -> "C1",
      "order" -> 1,
      "schoenflies" -> "C_1"
    |>,
    "contains_inversion" -> True,
    "contains_sigma_h" -> True,
    "conway_smith" -> "+-C_12",
    "crystal_family" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "crystal_system" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "crystallographic" -> False,
    "determinant_character" -> "Au",
    "family" -> <|"N" -> 12, "name" -> "Cnh"|>,
    "gap_smallgroup_id" -> {24, 9},
    "hermann_mauguin" -> "12/m",
    "hk" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "ihrig_golubitsky" -> "Z_12 (+) Z_2^c",
    "lattices" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "laue_class" -> <|"index" -> 1, "schoenflies" -> "C_12h"|>,
    "normalizer" -> <|
      "index" -> <|"reason" -> "continuous-group", "value" -> Null|>,
      "schoenflies" -> "D_infh"
    |>,
    "o3_conjugates" -> {},
    "olive" -> "Z_12 + Z_2^c",
    "orbifold" -> "12*",
    "order" -> 24,
    "polar" -> False,
    "principal_axis" -> {0, 0, 1},
    "product_form" -> <|
      "count" -> <|"direct" -> 9, "semidirect" -> 0|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C12", "C1211", "C125", "C127", "C2", "C3", "C32", "C4", "C43", "C6", "C65", "E"},
            "class_size" -> 1,
            "node" -> "n12",
            "o3_class" -> "C12",
            "order" -> 12,
            "schoenflies" -> "C_12"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n02",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "C_12 x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C12", "C1211", "C125", "C127", "C2", "C3", "C32", "C4", "C43", "C6", "C65", "E"},
            "class_size" -> 1,
            "node" -> "n12",
            "o3_class" -> "C12",
            "order" -> 12,
            "schoenflies" -> "C_12"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n03",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "C_12 x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C32", "C6", "C65", "E", "S12", "S1211", "S125", "S127", "S4", "S43"},
            "class_size" -> 1,
            "node" -> "n14",
            "o3_class" -> "S12",
            "order" -> 12,
            "schoenflies" -> "S_12"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "node" -> "n02",
            "o3_class" -> "S2",
            "order" -> 2,
            "schoenflies" -> "C_i"
          |>,
          "symbol" -> "S_12 x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C32", "C6", "C65", "E", "S12", "S1211", "S125", "S127", "S4", "S43"},
            "class_size" -> 1,
            "node" -> "n14",
            "o3_class" -> "S12",
            "order" -> 12,
            "schoenflies" -> "S_12"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "sh"},
            "class_size" -> 1,
            "node" -> "n03",
            "o3_class" -> "C1v",
            "order" -> 2,
            "schoenflies" -> "C_s"
          |>,
          "symbol" -> "S_12 x C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C4", "C43", "E", "S4", "S43", "i", "sh"},
            "class_size" -> 1,
            "node" -> "n11",
            "o3_class" -> "C4h",
            "order" -> 8,
            "schoenflies" -> "C_4h"
          |>,
          "K" -> <|
            "class_ids" -> {"C3", "C32", "E"},
            "class_size" -> 1,
            "node" -> "n04",
            "o3_class" -> "C3",
            "order" -> 3,
            "schoenflies" -> "C_3"
          |>,
          "symbol" -> "C_4h x C_3"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C32", "E", "S6", "S65", "i"},
            "class_size" -> 1,
            "node" -> "n09",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C4", "C43", "E"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C4",
            "order" -> 4,
            "schoenflies" -> "C_4"
          |>,
          "symbol" -> "S_6 x C_4"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C32", "E", "S6", "S65", "i"},
            "class_size" -> 1,
            "node" -> "n09",
            "o3_class" -> "S6",
            "order" -> 6,
            "schoenflies" -> "S_6"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "S4", "S43"},
            "class_size" -> 1,
            "node" -> "n07",
            "o3_class" -> "S4",
            "order" -> 4,
            "schoenflies" -> "S_4"
          |>,
          "symbol" -> "S_6 x S_4"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C32", "E", "S3", "S35", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C4", "C43", "E"},
            "class_size" -> 1,
            "node" -> "n05",
            "o3_class" -> "C4",
            "order" -> 4,
            "schoenflies" -> "C_4"
          |>,
          "symbol" -> "C_3h x C_4"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C32", "E", "S3", "S35", "sh"},
            "class_size" -> 1,
            "node" -> "n10",
            "o3_class" -> "C3h",
            "order" -> 6,
            "schoenflies" -> "C_3h"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "S4", "S43"},
            "class_size" -> 1,
            "node" -> "n07",
            "o3_class" -> "S4",
            "order" -> 4,
            "schoenflies" -> "S_4"
          |>,
          "symbol" -> "C_3h x S_4"
        |>
      },
      "rotation_subgroup" -> <|
        "improper_complements" -> {
          <|"kind" -> "direct", "node" -> "n02", "o3_class" -> "S2", "schoenflies" -> "C_i"|>,
          <|"kind" -> "direct", "node" -> "n03", "o3_class" -> "C1v", "schoenflies" -> "C_s"|>
        },
        "index" -> 2,
        "node" -> "n12",
        "o3_class" -> "C12",
        "schoenflies" -> "C_12"
      |>,
      "semidirect" -> {}
    |>,
    "rotation_subgroup" -> "C_12",
    "schoenflies" -> "C_12h",
    "schur_multiplier" -> <|
      "invariants" -> {2},
      "order" -> 2,
      "other_classes" -> 1,
      "spinor_class" -> "trivial"
    |>,
    "symmetry_number" -> 12,
    "type" -> "II"
  |>,
  "invariants" -> <|
    "hilbert_series" -> <|
      "denominator" -> {2, 2, 12},
      "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
    |>,
    "polynomial_ring" -> False,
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
        "degree" -> 12,
        "generator" -> True,
        "poly" -> <|
          "0,12,0" -> 1,
          "10,2,0" -> -66,
          "12,0,0" -> 1,
          "2,10,0" -> -66,
          "4,8,0" -> 495,
          "6,6,0" -> -924,
          "8,4,0" -> 495
        |>,
        "primary" -> True
      |>,
      <|
        "degree" -> 12,
        "generator" -> True,
        "poly" -> <|
          "1,11,0" -> -3,
          "11,1,0" -> 3,
          "3,9,0" -> 55,
          "5,7,0" -> -198,
          "7,5,0" -> 198,
          "9,3,0" -> -55
        |>,
        "primary" -> False
      |>
    },
    "vector_pairs" -> {
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 3|>,
          <|"a" -> 1, "b" -> 2, "count" -> 0|>,
          <|"a" -> 1, "b" -> 3, "count" -> 6|>,
          <|"a" -> 1, "b" -> 4, "count" -> 0|>,
          <|"a" -> 1, "b" -> 5, "count" -> 9|>,
          <|"a" -> 2, "b" -> 1, "count" -> 0|>,
          <|"a" -> 2, "b" -> 2, "count" -> 8|>,
          <|"a" -> 2, "b" -> 3, "count" -> 0|>,
          <|"a" -> 2, "b" -> 4, "count" -> 14|>,
          <|"a" -> 3, "b" -> 1, "count" -> 6|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 16|>,
          <|"a" -> 4, "b" -> 1, "count" -> 0|>,
          <|"a" -> 4, "b" -> 2, "count" -> 14|>,
          <|"a" -> 5, "b" -> 1, "count" -> 9|>
        },
        "kinds" -> {"polar", "polar"},
        "polynomials" -> {
          <|
            "a" -> 1,
            "b" -> 1,
            "basis" -> {
              <|"0,1,0;0,1,0" -> 1, "1,0,0;1,0,0" -> 1|>,
              <|"0,1,0;1,0,0" -> -1, "1,0,0;0,1,0" -> 1|>,
              <|"0,0,1;0,0,1" -> 1|>
            }
          |>,
          <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
          <|
            "a" -> 1,
            "b" -> 3,
            "basis" -> {
              <|"0,1,0;0,3,0" -> 1, "0,1,0;2,1,0" -> 1, "1,0,0;1,2,0" -> 1, "1,0,0;3,0,0" -> 1|>,
              <|"0,1,0;1,2,0" -> -1, "0,1,0;3,0,0" -> -1, "1,0,0;0,3,0" -> 1, "1,0,0;2,1,0" -> 1|>,
              <|"0,1,0;0,1,2" -> 1, "1,0,0;1,0,2" -> 1|>,
              <|"0,1,0;1,0,2" -> -1, "1,0,0;0,1,2" -> 1|>,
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
              <|"0,2,0;1,1,0" -> -1, "1,1,0;0,2,0" -> 1, "1,1,0;2,0,0" -> -1, "2,0,0;1,1,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,1,1;1,0,1" -> -1, "1,0,1;0,1,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|
            "a" -> 3,
            "b" -> 1,
            "basis" -> {
              <|"0,3,0;0,1,0" -> 1, "1,2,0;1,0,0" -> 1, "2,1,0;0,1,0" -> 1, "3,0,0;1,0,0" -> 1|>,
              <|"0,3,0;1,0,0" -> -1, "1,2,0;0,1,0" -> 1, "2,1,0;1,0,0" -> -1, "3,0,0;0,1,0" -> 1|>,
              <|"0,2,1;0,0,1" -> 1, "2,0,1;0,0,1" -> 1|>,
              <|"0,1,2;0,1,0" -> 1, "1,0,2;1,0,0" -> 1|>,
              <|"0,1,2;1,0,0" -> -1, "1,0,2;0,1,0" -> 1|>,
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
          <|"a" -> 2, "b" -> 1, "count" -> 4|>,
          <|"a" -> 2, "b" -> 2, "count" -> 8|>,
          <|"a" -> 2, "b" -> 3, "count" -> 10|>,
          <|"a" -> 2, "b" -> 4, "count" -> 14|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 7|>,
          <|"a" -> 4, "b" -> 2, "count" -> 14|>,
          <|"a" -> 5, "b" -> 1, "count" -> 0|>
        },
        "kinds" -> {"polar", "axial"},
        "polynomials" -> {
          <|"a" -> 1, "b" -> 1, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 3, "basis" -> {}|>,
          <|
            "a" -> 2,
            "b" -> 1,
            "basis" -> {
              <|"0,2,0;0,0,1" -> 1, "2,0,0;0,0,1" -> 1|>,
              <|"0,1,1;0,1,0" -> 1, "1,0,1;1,0,0" -> 1|>,
              <|"0,1,1;1,0,0" -> -1, "1,0,1;0,1,0" -> 1|>,
              <|"0,0,2;0,0,1" -> 1|>
            }
          |>,
          <|
            "a" -> 2,
            "b" -> 2,
            "basis" -> {
              <|"0,2,0;0,2,0" -> 1, "1,1,0;1,1,0" -> 2, "2,0,0;2,0,0" -> 1|>,
              <|"0,2,0;1,1,0" -> -1, "1,1,0;0,2,0" -> 1, "1,1,0;2,0,0" -> -1, "2,0,0;1,1,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,1,1;1,0,1" -> -1, "1,0,1;0,1,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|"a" -> 3, "b" -> 1, "basis" -> {}|>
        }
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 3|>,
          <|"a" -> 1, "b" -> 2, "count" -> 4|>,
          <|"a" -> 1, "b" -> 3, "count" -> 6|>,
          <|"a" -> 1, "b" -> 4, "count" -> 7|>,
          <|"a" -> 1, "b" -> 5, "count" -> 9|>,
          <|"a" -> 2, "b" -> 1, "count" -> 4|>,
          <|"a" -> 2, "b" -> 2, "count" -> 8|>,
          <|"a" -> 2, "b" -> 3, "count" -> 10|>,
          <|"a" -> 2, "b" -> 4, "count" -> 14|>,
          <|"a" -> 3, "b" -> 1, "count" -> 6|>,
          <|"a" -> 3, "b" -> 2, "count" -> 10|>,
          <|"a" -> 3, "b" -> 3, "count" -> 16|>,
          <|"a" -> 4, "b" -> 1, "count" -> 7|>,
          <|"a" -> 4, "b" -> 2, "count" -> 14|>,
          <|"a" -> 5, "b" -> 1, "count" -> 9|>
        },
        "kinds" -> {"axial", "axial"},
        "polynomials" -> {
          <|
            "a" -> 1,
            "b" -> 1,
            "basis" -> {
              <|"0,1,0;0,1,0" -> 1, "1,0,0;1,0,0" -> 1|>,
              <|"0,1,0;1,0,0" -> -1, "1,0,0;0,1,0" -> 1|>,
              <|"0,0,1;0,0,1" -> 1|>
            }
          |>,
          <|
            "a" -> 1,
            "b" -> 2,
            "basis" -> {
              <|"0,1,0;0,1,1" -> 1, "1,0,0;1,0,1" -> 1|>,
              <|"0,1,0;1,0,1" -> -1, "1,0,0;0,1,1" -> 1|>,
              <|"0,0,1;0,2,0" -> 1, "0,0,1;2,0,0" -> 1|>,
              <|"0,0,1;0,0,2" -> 1|>
            }
          |>,
          <|
            "a" -> 1,
            "b" -> 3,
            "basis" -> {
              <|"0,1,0;0,3,0" -> 1, "0,1,0;2,1,0" -> 1, "1,0,0;1,2,0" -> 1, "1,0,0;3,0,0" -> 1|>,
              <|"0,1,0;1,2,0" -> -1, "0,1,0;3,0,0" -> -1, "1,0,0;0,3,0" -> 1, "1,0,0;2,1,0" -> 1|>,
              <|"0,1,0;0,1,2" -> 1, "1,0,0;1,0,2" -> 1|>,
              <|"0,1,0;1,0,2" -> -1, "1,0,0;0,1,2" -> 1|>,
              <|"0,0,1;0,2,1" -> 1, "0,0,1;2,0,1" -> 1|>,
              <|"0,0,1;0,0,3" -> 1|>
            }
          |>,
          <|
            "a" -> 2,
            "b" -> 1,
            "basis" -> {
              <|"0,2,0;0,0,1" -> 1, "2,0,0;0,0,1" -> 1|>,
              <|"0,1,1;0,1,0" -> 1, "1,0,1;1,0,0" -> 1|>,
              <|"0,1,1;1,0,0" -> -1, "1,0,1;0,1,0" -> 1|>,
              <|"0,0,2;0,0,1" -> 1|>
            }
          |>,
          <|
            "a" -> 2,
            "b" -> 2,
            "basis" -> {
              <|"0,2,0;0,2,0" -> 1, "1,1,0;1,1,0" -> 2, "2,0,0;2,0,0" -> 1|>,
              <|"0,2,0;1,1,0" -> -1, "1,1,0;0,2,0" -> 1, "1,1,0;2,0,0" -> -1, "2,0,0;1,1,0" -> 1|>,
              <|"0,2,0;2,0,0" -> 1, "1,1,0;1,1,0" -> -2, "2,0,0;0,2,0" -> 1|>,
              <|"0,2,0;0,0,2" -> 1, "2,0,0;0,0,2" -> 1|>,
              <|"0,1,1;0,1,1" -> 1, "1,0,1;1,0,1" -> 1|>,
              <|"0,1,1;1,0,1" -> -1, "1,0,1;0,1,1" -> 1|>,
              <|"0,0,2;0,2,0" -> 1, "0,0,2;2,0,0" -> 1|>,
              <|"0,0,2;0,0,2" -> 1|>
            }
          |>,
          <|
            "a" -> 3,
            "b" -> 1,
            "basis" -> {
              <|"0,3,0;0,1,0" -> 1, "1,2,0;1,0,0" -> 1, "2,1,0;0,1,0" -> 1, "3,0,0;1,0,0" -> 1|>,
              <|"0,3,0;1,0,0" -> -1, "1,2,0;0,1,0" -> 1, "2,1,0;1,0,0" -> -1, "3,0,0;0,1,0" -> 1|>,
              <|"0,2,1;0,0,1" -> 1, "2,0,1;0,0,1" -> 1|>,
              <|"0,1,2;0,1,0" -> 1, "1,0,2;1,0,0" -> 1|>,
              <|"0,1,2;1,0,0" -> -1, "1,0,2;0,1,0" -> 1|>,
              <|"0,0,3;0,0,1" -> 1|>
            }
          |>
        }
      |>
    }
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/C12h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 1,
        "level" -> "Ag",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "Bg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E1g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E1g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E2g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E2g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E3g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E3g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E4g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E4g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E5g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E5g",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "Au",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "Bu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E1u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E1u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E2u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E2u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E3u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E3u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E4u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E4u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E5u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E5u",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 3,
        "level" -> "D(1)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 3|>,
            <|"irrep" -> "1E1g", "multiplicity" -> 2|>,
            <|"irrep" -> "1E2g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 7,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 7, 0, 9, 0}|>,
          "polar" -> <|"count" -> {3, 0, 9, 0, 9}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 7, 0, 2, 0, 0, 0, 0, 0, 0, 0, 6, 0, 3}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {3, 0, 6, 0, 0, 0, 0, 0, 0, 0, 2, 0, 7}
          |>
        |>
      |>,
      <|
        "dimension" -> 5,
        "level" -> "D(2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 5|>,
            <|"irrep" -> "1E1g", "multiplicity" -> 4|>,
            <|"irrep" -> "1E2g", "multiplicity" -> 3|>,
            <|"irrep" -> "1E3g", "multiplicity" -> 2|>,
            <|"irrep" -> "1E4g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 13,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 13, 0, 23, 0}|>,
          "polar" -> <|"count" -> {5, 0, 19, 0, 25}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 13, 0, 10, 0, 2, 0, 0, 0, 6, 0, 14, 0, 5}
          |>,
          "polar" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {5, 0, 14, 0, 6, 0, 0, 0, 2, 0, 10, 0, 13}
          |>
        |>
      |>
    }
  |>,
  "orbifold" -> <|
    "area" -> {1, 6},
    "cone_points" -> {
      <|
        "direction" -> {0, 0, 1},
        "orbit" -> 2,
        "order" -> 12,
        "stabilizer_node" -> "n12",
        "vertex" -> 0
      |>
    },
    "cross_cap" -> False,
    "euler_characteristic" -> {1, 12},
    "generic" -> <|"orbit" -> 0, "stabilizer_node" -> "n00"|>,
    "mirror" -> <|
      "arcs" -> {<|"orbit" -> 1, "side" -> 1, "stabilizer_node" -> "n03"|>},
      "corners" -> {}
    |>,
    "orientable" -> False,
    "orientation_space" -> <|
      "base" -> "rotation/C12#/orbifold",
      "seifert" -> <|
        "b" -> -2,
        "base_orientable" -> True,
        "euler_number" -> {1, 6},
        "fibers" -> {
          <|"alpha" -> 12, "beta" -> 11, "cone_point" -> 0|>,
          <|"alpha" -> 12, "beta" -> 11, "cone_point" -> 1|>
        },
        "first_homology_order" -> 24,
        "genus" -> 0
      |>,
      "sheets" -> 2
    |>,
    "presentation" -> <|
      "generators" -> {<|"element" -> 1, "side" -> 0|>, <|"element" -> 13, "side" -> 1|>},
      "relators" -> {
        <|"power" -> 2, "side" -> 1, "word" -> {{1, 1}}|>,
        <|"power" -> 12, "vertex_class" -> 0, "word" -> {{0, -1}}|>,
        <|"power" -> 1, "vertex_class" -> 1, "word" -> {{1, 1}, {0, 1}, {1, 1}, {0, -1}}|>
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
        "element" -> 10
      |>,
      "sides" -> {
        <|
          "element" -> 1,
          "from" -> 0,
          "kind" -> "glued",
          "normal" -> {0, 1, 0},
          "partner" -> 2,
          "sense" -> "reversed",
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
          "element" -> 11,
          "from" -> 2,
          "kind" -> "glued",
          "normal" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
          "partner" -> 0,
          "sense" -> "reversed",
          "to" -> 0
        |>
      },
      "vertex_classes" -> {
        <|"angle_sum" -> {1, 6}, "order" -> 12, "stratum" -> "cone point", "vertices" -> {0}|>,
        <|
          "angle_sum" -> {1, 1},
          "order" -> 1,
          "stratum" -> "mirror arc",
          "vertices" -> {1, 2}
        |>
      },
      "vertices" -> {{0, 0, 1}, {1, 0, 0}, {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0}}
    |>,
    "surface" -> "disk",
    "symbol" -> "rotation/C12h#/group/orbifold"
  |>,
  "permutation_representations" -> <|
    "actions" -> {
      <|
        "class_cycle_types" -> {
          {{1, 24}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{3, 8}},
          {{12, 2}},
          {{2, 12}},
          {{12, 2}},
          {{3, 8}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}},
          {{2, 12}},
          {{2, 12}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
        "degree" -> 24,
        "fixed_dimension" -> 3,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 19, 14, 15, 16, 17, 18, 12, 20, 21, 22, 23, 13},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 20, 15, 16, 17, 18, 12, 19, 21, 22, 23, 13, 14},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 21, 16, 17, 18, 12, 19, 20, 22, 23, 13, 14, 15},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 22, 17, 18, 12, 19, 20, 21, 23, 13, 14, 15, 16},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 23, 18, 12, 19, 20, 21, 22, 13, 14, 15, 16, 17},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 13, 12, 19, 20, 21, 22, 23, 14, 15, 16, 17, 18},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 14, 19, 20, 21, 22, 23, 13, 15, 16, 17, 18, 12},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 15, 20, 21, 22, 23, 13, 14, 16, 17, 18, 12, 19},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 21, 22, 23, 13, 14, 15, 17, 18, 12, 19, 20},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 22, 23, 13, 14, 15, 16, 18, 12, 19, 20, 21},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18, 23, 13, 14, 15, 16, 17, 12, 19, 20, 21, 22},
          {12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 0, 6, 7, 8, 9, 10, 11, 1, 2, 3, 4, 5},
          {13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 6, 0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11},
          {14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 7, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 0},
          {15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 8, 2, 3, 4, 5, 6, 7, 9, 10, 11, 0, 1},
          {16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 9, 3, 4, 5, 6, 7, 8, 10, 11, 0, 1, 2},
          {17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 10, 4, 5, 6, 7, 8, 9, 11, 0, 1, 2, 3},
          {18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 11, 5, 6, 7, 8, 9, 10, 0, 1, 2, 3, 4},
          {19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 1, 7, 8, 9, 10, 11, 0, 2, 3, 4, 5, 6},
          {20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 2, 8, 9, 10, 11, 0, 1, 3, 4, 5, 6, 7},
          {21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 3, 9, 10, 11, 0, 1, 2, 4, 5, 6, 7, 8},
          {22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 4, 10, 11, 0, 1, 2, 3, 5, 6, 7, 8, 9},
          {23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 5, 11, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10}
        },
        "seed" -> {1, 2, 4},
        "shape" -> "prism",
        "subgroup_node" -> "n00",
        "uniform_shapes" -> {"prism"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}},
          {{2, 6}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}},
          {{2, 6}},
          {{1, 12}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}}
        },
        "cosets" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "degree" -> 12,
        "fixed_dimension" -> 2,
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
        },
        "seed" -> {1, 2, 0},
        "shape" -> "regular polygon",
        "subgroup_node" -> "n03",
        "uniform_shapes" -> {"regular polygon"}
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
          {{1, 2}},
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
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}}
        },
        "cosets" -> {0, 12},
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
        "seed" -> {0, 0, 1},
        "shape" -> "segment",
        "subgroup_node" -> "n12",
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
          {{1, 1}},
          {{1, 1}}
        },
        "cosets" -> {0},
        "degree" -> 1,
        "fixed_dimension" -> 0,
        "images" -> {{0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}},
        "seed" -> {0, 0, 0},
        "shape" -> "point",
        "subgroup_node" -> "n15",
        "uniform_shapes" -> {}
      |>
    },
    "figures" -> {
      <|
        "class_cycle_types" -> {
          {{1, 24}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{3, 8}},
          {{12, 2}},
          {{2, 12}},
          {{12, 2}},
          {{3, 8}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}},
          {{2, 12}},
          {{2, 12}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}},
          {{12, 2}},
          {{6, 4}},
          {{4, 6}},
          {{6, 4}},
          {{12, 2}}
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
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 19, 14, 15, 16, 17, 18, 12, 20, 21, 22, 23, 13},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 20, 15, 16, 17, 18, 12, 19, 21, 22, 23, 13, 14},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 21, 16, 17, 18, 12, 19, 20, 22, 23, 13, 14, 15},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 22, 17, 18, 12, 19, 20, 21, 23, 13, 14, 15, 16},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 23, 18, 12, 19, 20, 21, 22, 13, 14, 15, 16, 17},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 13, 12, 19, 20, 21, 22, 23, 14, 15, 16, 17, 18},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 14, 19, 20, 21, 22, 23, 13, 15, 16, 17, 18, 12},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 15, 20, 21, 22, 23, 13, 14, 16, 17, 18, 12, 19},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 21, 22, 23, 13, 14, 15, 17, 18, 12, 19, 20},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 22, 23, 13, 14, 15, 16, 18, 12, 19, 20, 21},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18, 23, 13, 14, 15, 16, 17, 12, 19, 20, 21, 22},
          {12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 0, 6, 7, 8, 9, 10, 11, 1, 2, 3, 4, 5},
          {13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 6, 0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11},
          {14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 7, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 0},
          {15, 16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 8, 2, 3, 4, 5, 6, 7, 9, 10, 11, 0, 1},
          {16, 17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 9, 3, 4, 5, 6, 7, 8, 10, 11, 0, 1, 2},
          {17, 18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 10, 4, 5, 6, 7, 8, 9, 11, 0, 1, 2, 3},
          {18, 12, 19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 11, 5, 6, 7, 8, 9, 10, 0, 1, 2, 3, 4},
          {19, 20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 1, 7, 8, 9, 10, 11, 0, 2, 3, 4, 5, 6},
          {20, 21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 2, 8, 9, 10, 11, 0, 1, 3, 4, 5, 6, 7},
          {21, 22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 3, 9, 10, 11, 0, 1, 2, 4, 5, 6, 7, 8},
          {22, 23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 4, 10, 11, 0, 1, 2, 3, 5, 6, 7, 8, 9},
          {23, 13, 14, 15, 16, 17, 18, 12, 19, 20, 21, 22, 5, 11, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 2, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (16/21), "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (9/14), "size" -> 1|>,
          <|
            "copy" -> 5,
            "cos" -> (16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 6, "cos" -> (11/21), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 8, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 9, "cos" -> (16/21), "size" -> 1|>,
          <|"copy" -> 10, "cos" -> (37/42), "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 12, "cos" -> -1, "size" -> 1|>,
          <|"copy" -> 13, "cos" -> (-11/21), "size" -> 1|>,
          <|
            "copy" -> 14,
            "cos" -> (-16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 15, "cos" -> (-9/14), "size" -> 1|>,
          <|"copy" -> 16, "cos" -> (-16/21), "size" -> 1|>,
          <|"copy" -> 17, "cos" -> (-37/42), "size" -> 1|>,
          <|
            "copy" -> 18,
            "cos" -> (-16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|
            "copy" -> 19,
            "cos" -> (-16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 20, "cos" -> (-37/42), "size" -> 1|>,
          <|"copy" -> 21, "cos" -> (-16/21), "size" -> 1|>,
          <|"copy" -> 22, "cos" -> (-9/14), "size" -> 1|>,
          <|
            "copy" -> 23,
            "cos" -> (-16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {-2, 1, 4},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            4
          },
          {-1, -2, 4},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {2, -1, 4},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            4
          },
          {-1, -2, -4},
          {1, 2, -4},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {-2, 1, -4},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -4
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {2, -1, -4},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -4
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -4
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{3, 4}},
          {{6, 2}},
          {{1, 12}},
          {{6, 2}},
          {{3, 4}},
          {{2, 6}},
          {{3, 4}},
          {{6, 2}},
          {{2, 6}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}},
          {{6, 2}},
          {{6, 2}},
          {{2, 6}},
          {{6, 2}},
          {{6, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}, {0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 2,
        "cosets" -> {0, 1, 2, 3, 4, 5, 12, 14, 15, 16, 17, 18},
        "degree" -> 12,
        "figure" -> <|"kind" -> "helix", "vector" -> {1, 2, 0}|>,
        "hands" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "images" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 3, 4, 5, 0, 7, 8, 9, 10, 11, 6},
          {2, 3, 4, 5, 0, 1, 8, 9, 10, 11, 6, 7},
          {3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8},
          {4, 5, 0, 1, 2, 3, 10, 11, 6, 7, 8, 9},
          {5, 0, 1, 2, 3, 4, 11, 6, 7, 8, 9, 10},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 3, 4, 5, 0, 7, 8, 9, 10, 11, 6},
          {2, 3, 4, 5, 0, 1, 8, 9, 10, 11, 6, 7},
          {3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8},
          {4, 5, 0, 1, 2, 3, 10, 11, 6, 7, 8, 9},
          {5, 0, 1, 2, 3, 4, 11, 6, 7, 8, 9, 10},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 9, 10, 11, 6, 1, 2, 3, 4, 5, 0},
          {8, 9, 10, 11, 6, 7, 2, 3, 4, 5, 0, 1},
          {9, 10, 11, 6, 7, 8, 3, 4, 5, 0, 1, 2},
          {10, 11, 6, 7, 8, 9, 4, 5, 0, 1, 2, 3},
          {11, 6, 7, 8, 9, 10, 5, 0, 1, 2, 3, 4},
          {7, 8, 9, 10, 11, 6, 1, 2, 3, 4, 5, 0},
          {8, 9, 10, 11, 6, 7, 2, 3, 4, 5, 0, 1},
          {9, 10, 11, 6, 7, 8, 3, 4, 5, 0, 1, 2},
          {10, 11, 6, 7, 8, 9, 4, 5, 0, 1, 2, 3},
          {11, 6, 7, 8, 9, 10, 5, 0, 1, 2, 3, 4}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "same_hand" -> True, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            "same_hand" -> True,
            "size" -> 1
          |>,
          <|"copy" -> 2, "cos" -> (1/2), "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 3, "cos" -> 0, "same_hand" -> True, "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (1/2), "same_hand" -> True, "size" -> 1|>,
          <|
            "copy" -> 5,
            "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            "same_hand" -> True,
            "size" -> 1
          |>,
          <|"copy" -> 6, "cos" -> 1, "same_hand" -> False, "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            "same_hand" -> False,
            "size" -> 1
          |>,
          <|"copy" -> 8, "cos" -> (1/2), "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 9, "cos" -> 0, "same_hand" -> False, "size" -> 1|>,
          <|"copy" -> 10, "cos" -> (1/2), "same_hand" -> False, "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            "same_hand" -> False,
            "size" -> 1
          |>
        },
        "rank" -> 12,
        "site_node" -> "n03",
        "subgroup_node" -> "n01",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 2, 0},
          {-1, -2, 0},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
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
          {-2, 1, 0},
          {2, -1, 0},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}},
          {{2, 6}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}},
          {{1, 12}},
          {{2, 6}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}}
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
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|
            "copy" -> 1,
            "cos" -> (16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 2, "cos" -> (37/42), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> (16/21), "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (9/14), "size" -> 1|>,
          <|
            "copy" -> 5,
            "cos" -> (16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 6, "cos" -> (11/21), "size" -> 1|>,
          <|
            "copy" -> 7,
            "cos" -> (16/21 + -5/21 Exp[2 Pi I/12] + 5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>,
          <|"copy" -> 8, "cos" -> (9/14), "size" -> 1|>,
          <|"copy" -> 9, "cos" -> (16/21), "size" -> 1|>,
          <|"copy" -> 10, "cos" -> (37/42), "size" -> 1|>,
          <|
            "copy" -> 11,
            "cos" -> (16/21 + 5/21 Exp[2 Pi I/12] + -5/42 Exp[2 Pi I 3/12]),
            "size" -> 1
          |>
        },
        "rank" -> 12,
        "site_node" -> "n00",
        "subgroup_node" -> "n02",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 4},
          {-1, -2, -4},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            4
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -4
          },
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
          {-2, 1, 4},
          {2, -1, -4},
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
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            4
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -4
          },
          {-1, -2, 4},
          {1, 2, -4},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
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
          {2, -1, 4},
          {-2, 1, -4},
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
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            4
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -4
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 12}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}},
          {{2, 6}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}},
          {{2, 6}},
          {{1, 12}},
          {{12, 1}},
          {{6, 2}},
          {{4, 3}},
          {{3, 4}},
          {{12, 1}},
          {{12, 1}},
          {{3, 4}},
          {{4, 3}},
          {{6, 2}},
          {{12, 1}}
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
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
          {6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0},
          {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1},
          {3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2},
          {4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3},
          {5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4},
          {7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6},
          {8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7},
          {9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8},
          {10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9},
          {11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 5, "cos" -> (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), "size" -> 1|>,
          <|"copy" -> 6, "cos" -> -1, "size" -> 1|>,
          <|"copy" -> 7, "cos" -> (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), "size" -> 1|>,
          <|"copy" -> 8, "cos" -> (-1/2), "size" -> 1|>,
          <|"copy" -> 9, "cos" -> 0, "size" -> 1|>,
          <|"copy" -> 10, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 11, "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), "size" -> 1|>
        },
        "rank" -> 12,
        "site_node" -> "n03",
        "subgroup_node" -> "n03",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 2, 0},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {-2, 1, 0},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {-1, -2, 0},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {2, -1, 0},
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 8}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{1, 8}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{1, 8}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{2, 4}},
          {{2, 4}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}},
          {{2, 4}},
          {{4, 2}}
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
        "cosets" -> {0, 1, 2, 3, 12, 13, 14, 16},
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
          {1, 2, 3, 0, 7, 6, 4, 5},
          {2, 3, 0, 1, 5, 4, 7, 6},
          {3, 0, 1, 2, 6, 7, 5, 4},
          {0, 1, 2, 3, 4, 5, 6, 7},
          {1, 2, 3, 0, 7, 6, 4, 5},
          {2, 3, 0, 1, 5, 4, 7, 6},
          {3, 0, 1, 2, 6, 7, 5, 4},
          {0, 1, 2, 3, 4, 5, 6, 7},
          {1, 2, 3, 0, 7, 6, 4, 5},
          {2, 3, 0, 1, 5, 4, 7, 6},
          {3, 0, 1, 2, 6, 7, 5, 4},
          {4, 7, 5, 6, 0, 2, 3, 1},
          {5, 6, 4, 7, 2, 0, 1, 3},
          {6, 4, 7, 5, 3, 1, 2, 0},
          {4, 7, 5, 6, 0, 2, 3, 1},
          {7, 5, 6, 4, 1, 3, 0, 2},
          {5, 6, 4, 7, 2, 0, 1, 3},
          {6, 4, 7, 5, 3, 1, 2, 0},
          {7, 5, 6, 4, 1, 3, 0, 2},
          {5, 6, 4, 7, 2, 0, 1, 3},
          {6, 4, 7, 5, 3, 1, 2, 0},
          {4, 7, 5, 6, 0, 2, 3, 1},
          {7, 5, 6, 4, 1, 3, 0, 2}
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
        "subgroup_node" -> "n04",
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {2, -1, 5},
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
          {-2, 1, 5},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {2, -1, -5},
          {-2, 1, -5},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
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
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{1, 6}},
          {{3, 2}},
          {{3, 2}},
          {{2, 3}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}},
          {{6, 1}},
          {{6, 1}},
          {{2, 3}},
          {{6, 1}},
          {{6, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3},
          {4, 5, 6, 7},
          {8, 9, 10, 11},
          {12, 13, 14, 15},
          {16, 17, 18, 19},
          {20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 12, 14, 15},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {{1, 2, 5}, {-2, 1, 5}, {-1, -2, 5}, {2, -1, 5}},
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> {{0, 1, 2}, {3, 4, 5}},
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 0, 4, 5, 3},
          {2, 0, 1, 5, 3, 4},
          {3, 4, 5, 0, 1, 2},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 3, 1, 2, 0},
          {5, 3, 4, 2, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 4, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 5, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 6,
        "site_node" -> "n00",
        "subgroup_node" -> "n05",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {-2, 1, 5},
          {-1, -2, 5},
          {2, -1, 5},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, -5},
          {2, -1, -5},
          {1, 2, -5},
          {-2, 1, -5},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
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
            -5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{1, 6}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|"kind" -> "line", "vector" -> {1, 2, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), "size" -> 1|>,
          <|"copy" -> 2, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 3, "cos" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "cos" -> (1/2), "size" -> 1|>,
          <|"copy" -> 5, "cos" -> (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), "size" -> 1|>
        },
        "rank" -> 6,
        "site_node" -> "n03",
        "subgroup_node" -> "n06",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 2, 0},
          {-1, -2, 0},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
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
          {-2, 1, 0},
          {2, -1, 0},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{2, 3}},
          {{2, 3}},
          {{3, 2}},
          {{6, 1}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}},
          {{3, 2}},
          {{6, 1}},
          {{1, 6}},
          {{6, 1}},
          {{3, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3},
          {4, 5, 6, 7},
          {8, 9, 10, 11},
          {12, 13, 14, 15},
          {16, 17, 18, 19},
          {20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3, 4, 5},
        "degree" -> 6,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {{1, 2, 5}, {-1, -2, 5}, {-2, 1, -5}, {2, -1, -5}},
          "shape" -> "disphenoid",
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {3, 4, 5, 0, 1, 2},
          {3, 4, 5, 0, 1, 2},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1},
          {4, 5, 0, 1, 2, 3},
          {5, 0, 1, 2, 3, 4},
          {0, 1, 2, 3, 4, 5},
          {1, 2, 3, 4, 5, 0},
          {2, 3, 4, 5, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 4, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 4, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 5, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 6,
        "site_node" -> "n00",
        "subgroup_node" -> "n07",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {-1, -2, 5},
          {-2, 1, -5},
          {2, -1, -5},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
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
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {-2, 1, 5},
          {2, -1, 5},
          {-1, -2, -5},
          {1, 2, -5},
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
          {{1, 4}},
          {{2, 2}},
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
        "cosets" -> {0, 1, 12, 14},
        "degree" -> 4,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 2, 5},
            {
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {-1, -2, 5},
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            }
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> {{0, 1}, {2, 3}},
        "images" -> {
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {0, 1, 2, 3},
          {1, 0, 3, 2},
          {2, 3, 0, 1},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
          {3, 2, 1, 0},
          {2, 3, 0, 1},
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
        "subgroup_node" -> "n08",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {-2, 1, 5},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {2, -1, 5},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, -5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, 2, -5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {-2, 1, -5},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {2, -1, -5},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3, 4, 5},
          {6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17},
          {18, 19, 20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3},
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
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n00",
        "subgroup_node" -> "n09",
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {2, -1, 5},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {-2, 1, -5},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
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
          {-2, 1, 5},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {2, -1, -5},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{2, 2}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{4, 1}},
          {{1, 4}},
          {{4, 1}},
          {{2, 2}},
          {{4, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2, 3},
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
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {2, 3, 0, 1},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {3, 0, 1, 2},
          {0, 1, 2, 3},
          {1, 2, 3, 0},
          {2, 3, 0, 1},
          {3, 0, 1, 2}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 3, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 3, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 4,
        "site_node" -> "n03",
        "subgroup_node" -> "n10",
        "vertex_shape" -> "regular polygon",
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {2, -1, 0},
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
          {-2, 1, 0},
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          }
        }
      |>,
      <|
        "class_cycle_types" -> {
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}},
          {{3, 1}},
          {{3, 1}},
          {{1, 3}},
          {{3, 1}},
          {{3, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2, 3}, {4, 5, 6, 7}, {8, 9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1, 2},
        "degree" -> 3,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {{1, 2, 0}, {-2, 1, 0}, {-1, -2, 0}, {2, -1, 0}},
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1},
          {1, 2, 0},
          {2, 0, 1},
          {0, 1, 2},
          {1, 2, 0},
          {2, 0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 4, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>,
          <|"copy" -> 2, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 3,
        "site_node" -> "n03",
        "subgroup_node" -> "n11",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 2, 0},
          {-2, 1, 0},
          {-1, -2, 0},
          {2, -1, 0},
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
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
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}, {1}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 12},
        "degree" -> 2,
        "figure" -> <|"kind" -> "point", "orbit" -> 2, "vector" -> {0, 0, 1}|>,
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
          <|"copy" -> 0, "cos" -> 1, "size" -> 1|>,
          <|"copy" -> 1, "cos" -> -1, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n12",
        "subgroup_node" -> "n12",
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
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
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
          {{2, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
        "figure" -> <|
          "kind" -> "polygon",
          "points" -> {
            {1, 2, 0},
            {
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              0
            },
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              0
            },
            {-1, -2, 0},
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              0
            },
            {
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              0
            }
          },
          "shape" -> "regular polygon",
          "vector" -> {1, 2, 0}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 6, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n03",
        "subgroup_node" -> "n13",
        "vertex_shape" -> "regular polygon",
        "vertices" -> {
          {1, 2, 0},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            0
          },
          {-1, -2, 0},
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
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          },
          {-2, 1, 0},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            0
          },
          {2, -1, 0},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            0
          }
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
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{2, 1}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}},
          {{2, 1}},
          {{1, 2}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {
          {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          {12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        },
        "copies_per_vertex" -> 1,
        "cosets" -> {0, 1},
        "degree" -> 2,
        "figure" -> <|
          "kind" -> "polyhedron",
          "points" -> {
            {1, 2, 5},
            {
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              5
            },
            {-1, -2, 5},
            {
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              5
            },
            {
              (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              -5
            },
            {-2, 1, -5},
            {
              (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              -5
            },
            {
              (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
              (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
              -5
            },
            {2, -1, -5},
            {
              (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
              (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
              -5
            }
          },
          "shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
          "vector" -> {1, 2, 5}
        |>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {1, 0},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1},
          {0, 1},
          {1, 0},
          {0, 1},
          {1, 0},
          {0, 1}
        },
        "pair_classes" -> {
          <|"copy" -> 0, "shared_vertices" -> 12, "size" -> 1|>,
          <|"copy" -> 1, "shared_vertices" -> 0, "size" -> 1|>
        },
        "rank" -> 2,
        "site_node" -> "n00",
        "subgroup_node" -> "n14",
        "vertex_shape" -> <|"reason" -> "not-a-named-shape", "value" -> Null|>,
        "vertices" -> {
          {1, 2, 5},
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            5
          },
          {-1, -2, 5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {-2, 1, -5},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            -5
          },
          {2, -1, -5},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {-2, 1, 5},
          {
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            5
          },
          {2, -1, 5},
          {
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            5
          },
          {
            (1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (-1/2 + -2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
            (-1 + Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {-1, -2, -5},
          {
            (-1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (-1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {
            (1/2 + 2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
            (1 + -1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]),
            -5
          },
          {1, 2, -5}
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
          {{1, 1}},
          {{1, 1}}
        },
        "compound" -> <|"reason" -> "not-a-regular-compound", "value" -> Null|>,
        "copies" -> {{0}},
        "copies_per_vertex" -> 1,
        "cosets" -> {0},
        "degree" -> 1,
        "figure" -> <|"kind" -> "point", "orbit" -> 3, "vector" -> {0, 0, 0}|>,
        "hands" -> <|"reason" -> "one-class-under-the-rotations", "value" -> Null|>,
        "images" -> {{0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}, {0}},
        "pair_classes" -> {<|"copy" -> 0, "size" -> 1|>},
        "rank" -> 1,
        "site_node" -> "n15",
        "subgroup_node" -> "n15",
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
        "n15"
      },
      "rows" -> {
        {24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {12, 0, 0, 12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 6, 6, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {6, 6, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0},
        {4, 4, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0},
        {4, 0, 4, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0},
        {4, 0, 0, 4, 4, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0},
        {3, 3, 3, 3, 0, 3, 3, 3, 0, 0, 0, 3, 0, 0, 0, 0},
        {2, 2, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0},
        {2, 2, 2, 2, 2, 0, 2, 0, 2, 2, 2, 0, 0, 2, 0, 0},
        {2, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0, 0, 2, 0},
        {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
      }
    |>
  |>,
  "schema" -> "point-group-atlas/group/1",
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 12,
      "residues" -> {
        <|"even" -> {0}, "irrep" -> "A_g", "irrep_id" -> "Ag", "odd" -> {}|>,
        <|"even" -> {6}, "irrep" -> "B_g", "irrep_id" -> "Bg", "odd" -> {}|>,
        <|"even" -> {1}, "irrep" -> "1E_1g", "irrep_id" -> "1E1g", "odd" -> {}|>,
        <|"even" -> {11}, "irrep" -> "2E_1g", "irrep_id" -> "2E1g", "odd" -> {}|>,
        <|"even" -> {2}, "irrep" -> "1E_2g", "irrep_id" -> "1E2g", "odd" -> {}|>,
        <|"even" -> {10}, "irrep" -> "2E_2g", "irrep_id" -> "2E2g", "odd" -> {}|>,
        <|"even" -> {3}, "irrep" -> "1E_3g", "irrep_id" -> "1E3g", "odd" -> {}|>,
        <|"even" -> {9}, "irrep" -> "2E_3g", "irrep_id" -> "2E3g", "odd" -> {}|>,
        <|"even" -> {4}, "irrep" -> "1E_4g", "irrep_id" -> "1E4g", "odd" -> {}|>,
        <|"even" -> {8}, "irrep" -> "2E_4g", "irrep_id" -> "2E4g", "odd" -> {}|>,
        <|"even" -> {5}, "irrep" -> "1E_5g", "irrep_id" -> "1E5g", "odd" -> {}|>,
        <|"even" -> {7}, "irrep" -> "2E_5g", "irrep_id" -> "2E5g", "odd" -> {}|>,
        <|"even" -> {}, "irrep" -> "A_u", "irrep_id" -> "Au", "odd" -> {0}|>,
        <|"even" -> {}, "irrep" -> "B_u", "irrep_id" -> "Bu", "odd" -> {6}|>,
        <|"even" -> {}, "irrep" -> "1E_1u", "irrep_id" -> "1E1u", "odd" -> {1}|>,
        <|"even" -> {}, "irrep" -> "2E_1u", "irrep_id" -> "2E1u", "odd" -> {11}|>,
        <|"even" -> {}, "irrep" -> "1E_2u", "irrep_id" -> "1E2u", "odd" -> {2}|>,
        <|"even" -> {}, "irrep" -> "2E_2u", "irrep_id" -> "2E2u", "odd" -> {10}|>,
        <|"even" -> {}, "irrep" -> "1E_3u", "irrep_id" -> "1E3u", "odd" -> {3}|>,
        <|"even" -> {}, "irrep" -> "2E_3u", "irrep_id" -> "2E3u", "odd" -> {9}|>,
        <|"even" -> {}, "irrep" -> "1E_4u", "irrep_id" -> "1E4u", "odd" -> {4}|>,
        <|"even" -> {}, "irrep" -> "2E_4u", "irrep_id" -> "2E4u", "odd" -> {8}|>,
        <|"even" -> {}, "irrep" -> "1E_5u", "irrep_id" -> "1E5u", "odd" -> {5}|>,
        <|"even" -> {}, "irrep" -> "2E_5u", "irrep_id" -> "2E5u", "odd" -> {7}|>
      }
    |>,
    "closed_form" -> <|
      "abelian_index" -> 1,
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
      "flip" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
      "multiplicity" -> {
        <|"even" -> "n_12(J,0)", "irrep" -> "A_g", "irrep_id" -> "Ag", "odd" -> "0"|>,
        <|"even" -> "n_12(J,6)", "irrep" -> "B_g", "irrep_id" -> "Bg", "odd" -> "0"|>,
        <|"even" -> "n_12(J,1)", "irrep" -> "1E_1g", "irrep_id" -> "1E1g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,1)", "irrep" -> "2E_1g", "irrep_id" -> "2E1g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,2)", "irrep" -> "1E_2g", "irrep_id" -> "1E2g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,2)", "irrep" -> "2E_2g", "irrep_id" -> "2E2g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,3)", "irrep" -> "1E_3g", "irrep_id" -> "1E3g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,3)", "irrep" -> "2E_3g", "irrep_id" -> "2E3g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,4)", "irrep" -> "1E_4g", "irrep_id" -> "1E4g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,4)", "irrep" -> "2E_4g", "irrep_id" -> "2E4g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,5)", "irrep" -> "1E_5g", "irrep_id" -> "1E5g", "odd" -> "0"|>,
        <|"even" -> "n_12(J,5)", "irrep" -> "2E_5g", "irrep_id" -> "2E5g", "odd" -> "0"|>,
        <|"even" -> "0", "irrep" -> "A_u", "irrep_id" -> "Au", "odd" -> "n_12(J,0)"|>,
        <|"even" -> "0", "irrep" -> "B_u", "irrep_id" -> "Bu", "odd" -> "n_12(J,6)"|>,
        <|"even" -> "0", "irrep" -> "1E_1u", "irrep_id" -> "1E1u", "odd" -> "n_12(J,1)"|>,
        <|"even" -> "0", "irrep" -> "2E_1u", "irrep_id" -> "2E1u", "odd" -> "n_12(J,1)"|>,
        <|"even" -> "0", "irrep" -> "1E_2u", "irrep_id" -> "1E2u", "odd" -> "n_12(J,2)"|>,
        <|"even" -> "0", "irrep" -> "2E_2u", "irrep_id" -> "2E2u", "odd" -> "n_12(J,2)"|>,
        <|"even" -> "0", "irrep" -> "1E_3u", "irrep_id" -> "1E3u", "odd" -> "n_12(J,3)"|>,
        <|"even" -> "0", "irrep" -> "2E_3u", "irrep_id" -> "2E3u", "odd" -> "n_12(J,3)"|>,
        <|"even" -> "0", "irrep" -> "1E_4u", "irrep_id" -> "1E4u", "odd" -> "n_12(J,4)"|>,
        <|"even" -> "0", "irrep" -> "2E_4u", "irrep_id" -> "2E4u", "odd" -> "n_12(J,4)"|>,
        <|"even" -> "0", "irrep" -> "1E_5u", "irrep_id" -> "1E5u", "odd" -> "n_12(J,5)"|>,
        <|"even" -> "0", "irrep" -> "2E_5u", "irrep_id" -> "2E5u", "odd" -> "n_12(J,5)"|>
      },
      "parity_label_map" -> <|
        "1E_1g" -> "1E_1u",
        "1E_1u" -> "1E_1g",
        "1E_2g" -> "1E_2u",
        "1E_2u" -> "1E_2g",
        "1E_3g" -> "1E_3u",
        "1E_3u" -> "1E_3g",
        "1E_4g" -> "1E_4u",
        "1E_4u" -> "1E_4g",
        "1E_5g" -> "1E_5u",
        "1E_5u" -> "1E_5g",
        "2E_1g" -> "2E_1u",
        "2E_1u" -> "2E_1g",
        "2E_2g" -> "2E_2u",
        "2E_2u" -> "2E_2g",
        "2E_3g" -> "2E_3u",
        "2E_3u" -> "2E_3g",
        "2E_4g" -> "2E_4u",
        "2E_4u" -> "2E_4g",
        "2E_5g" -> "2E_5u",
        "2E_5u" -> "2E_5g",
        "A_g" -> "A_u",
        "A_u" -> "A_g",
        "B_g" -> "B_u",
        "B_u" -> "B_g"
      |>,
      "parity_rule" -> "D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)",
      "self_conjugacy_condition" -> "2m = 0 (mod N)",
      "structure_theorem" -> "A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m"
    |>,
    "enumerated" -> <|
      "J_max" -> 10,
      "J_min" -> 0,
      "block_count" -> 121,
      "blocks" -> {
        <|
          "J" -> 0,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 1,
          "irrep" -> "A_u",
          "irrep_id" -> "Au",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 1,
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "dim" -> 1,
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 2,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "A_u",
          "irrep_id" -> "Au",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "1E_2u",
          "irrep_id" -> "1E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "2E_2u",
          "irrep_id" -> "2E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 3,
          "dim" -> 1,
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 4,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "A_u",
          "irrep_id" -> "Au",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "1E_2u",
          "irrep_id" -> "1E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "2E_2u",
          "irrep_id" -> "2E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "1E_4u",
          "irrep_id" -> "1E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "2E_4u",
          "irrep_id" -> "2E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 5,
          "dim" -> 1,
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 1,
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
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 2,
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
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 6,
          "dim" -> 1,
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "A_u",
          "irrep_id" -> "Au",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "B_u",
          "irrep_id" -> "Bu",
          "kappa" -> 1,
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
          "irrep" -> "B_u",
          "irrep_id" -> "Bu",
          "kappa" -> 2,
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
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "1E_2u",
          "irrep_id" -> "1E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_2u",
          "irrep_id" -> "2E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "1E_4u",
          "irrep_id" -> "1E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_4u",
          "irrep_id" -> "2E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 7,
          "dim" -> 1,
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 1,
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
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 2,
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
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 8,
          "dim" -> 1,
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "A_u",
          "irrep_id" -> "Au",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "B_u",
          "irrep_id" -> "Bu",
          "kappa" -> 1,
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
          "irrep" -> "B_u",
          "irrep_id" -> "Bu",
          "kappa" -> 2,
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
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_2u",
          "irrep_id" -> "1E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_2u",
          "irrep_id" -> "2E2u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_4u",
          "irrep_id" -> "1E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_4u",
          "irrep_id" -> "1E4u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_4u",
          "irrep_id" -> "2E4u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_4u",
          "irrep_id" -> "2E4u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 9,
          "dim" -> 1,
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "A_g",
          "irrep_id" -> "Ag",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 0,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 1,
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
          "irrep" -> "B_g",
          "irrep_id" -> "Bg",
          "kappa" -> 2,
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
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -1,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -10,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -10|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -2,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -2|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 10,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 10|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -4,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -4|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 8,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 8|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> -7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_m" -> -5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 10,
          "dim" -> 1,
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_m" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "m" -> 7|>}, "mu" -> 1|>}
        |>
      },
      "vector_count" -> 121
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 12},
      "numerators" -> {
        <|
          "coefficients" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "A_g",
          "irrep_id" -> "Ag"
        |>,
        <|"coefficients" -> {0, 0, 0, 0, 0, 0, 2}, "irrep" -> "B_g", "irrep_id" -> "Bg"|>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g"
        |>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g"
        |>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g"
        |>,
        <|
          "coefficients" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 1},
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 1, 0, 0, 0, 1},
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "1E_5g",
          "irrep_id" -> "1E5g"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "2E_5g",
          "irrep_id" -> "2E5g"
        |>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "A_u",
          "irrep_id" -> "Au"
        |>,
        <|"coefficients" -> {0, 0, 0, 0, 0, 0, 0, 2}, "irrep" -> "B_u", "irrep_id" -> "Bu"|>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_1u",
          "irrep_id" -> "1E1u"
        |>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_1u",
          "irrep_id" -> "2E1u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_2u",
          "irrep_id" -> "1E2u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_2u",
          "irrep_id" -> "2E2u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_3u",
          "irrep_id" -> "1E3u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_3u",
          "irrep_id" -> "2E3u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
          "irrep" -> "1E_4u",
          "irrep_id" -> "1E4u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
          "irrep" -> "2E_4u",
          "irrep_id" -> "2E4u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "1E_5u",
          "irrep_id" -> "1E5u"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "2E_5u",
          "irrep_id" -> "2E5u"
        |>
      }
    |>,
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 11,
    "count" -> 16,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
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
            "irrep" -> "1E1g",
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
            "irrep" -> "2E1g",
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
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
            "irrep" -> "1E5g",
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
            "irrep" -> "2E5g",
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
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
            "irrep" -> "1E1u",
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
            "irrep" -> "2E1u",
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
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
            "irrep" -> "1E5u",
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
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 24, "o3_class" -> "C1", "order" -> 1, "schoenflies" -> "C_1"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 6},
        "id" -> "n01",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 6},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 6,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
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
            "irrep" -> "1E1g",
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
            "irrep" -> "2E1g",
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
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
            "irrep" -> "1E5g",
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
            "irrep" -> "2E5g",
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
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
            "irrep" -> "1E1u",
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
            "irrep" -> "2E1u",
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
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
            "irrep" -> "1E5u",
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
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C2", "order" -> 2, "schoenflies" -> "C_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 12, 14, 15, 16, 17, 18}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 12},
        "id" -> "n02",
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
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
            "irrep" -> "1E1g",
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
            "irrep" -> "2E1g",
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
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
            "irrep" -> "1E5g",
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
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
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
            "irrep" -> "1E1u",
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
            "irrep" -> "2E1u",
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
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
            "irrep" -> "1E5u",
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
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "S2", "order" -> 2, "schoenflies" -> "S_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 13},
        "id" -> "n03",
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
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
            "irrep" -> "1E1g",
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
            "irrep" -> "2E1g",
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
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
            "irrep" -> "1E5g",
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
            "irrep" -> "2E5g",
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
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
            "irrep" -> "1E1u",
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
            "irrep" -> "2E1u",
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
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
            "irrep" -> "1E5u",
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
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 12, "o3_class" -> "C1v", "order" -> 2, "schoenflies" -> "C_1v"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 8, 4},
            "setting" -> {
              <|
                "g_class" -> "C32",
                "g_index" -> 8,
                "g_symbol" -> "C_3^2",
                "h_index" -> 1,
                "h_symbol" -> "C_3"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3g",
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
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3u",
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
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 4, 8},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 4, 8},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 4,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 8, "o3_class" -> "C3", "order" -> 3, "schoenflies" -> "C_3"|>,
        "transversal" -> {0, 1, 2, 3, 12, 13, 14, 16}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 9, 6, 3},
            "setting" -> {
              <|
                "g_class" -> "C43",
                "g_index" -> 9,
                "g_symbol" -> "C_4^3",
                "h_index" -> 1,
                "h_symbol" -> "C_4"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2g",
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
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4g",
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
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2u",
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
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4u",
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
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 3, 6, 9},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 3, 6, 9},
          "setting" -> {
            <|
              "g_class" -> "C4",
              "g_index" -> 3,
              "g_symbol" -> "C_4",
              "h_index" -> 1,
              "h_symbol" -> "C_4"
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C4", "order" -> 4, "schoenflies" -> "C_4"|>,
        "transversal" -> {0, 1, 2, 12, 14, 15}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 6, 12, 13},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 6, 12, 13},
          "setting" -> {
            <|
              "g_class" -> "C2",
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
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
            "irrep" -> "1E1g",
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
            "irrep" -> "2E1g",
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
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
            "irrep" -> "1E5g",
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
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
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
            "irrep" -> "1E1u",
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
            "irrep" -> "2E1u",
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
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
            "irrep" -> "1E5u",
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
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "C2h", "order" -> 4, "schoenflies" -> "C_2h"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 6, 21, 16},
            "setting" -> {
              <|
                "g_class" -> "C2",
                "g_index" -> 6,
                "g_symbol" -> "C_2",
                "h_index" -> 1,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "S43",
                "g_index" -> 21,
                "g_symbol" -> "S_4^3",
                "h_index" -> 2,
                "h_symbol" -> "S_4"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2g",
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
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4g",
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
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2u",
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
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4u",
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
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 6, 16, 21},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 6, 16, 21},
          "setting" -> {
            <|
              "g_class" -> "C2",
              "g_index" -> 6,
              "g_symbol" -> "C_2",
              "h_index" -> 1,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "S4",
              "g_index" -> 16,
              "g_symbol" -> "S_4",
              "h_index" -> 2,
              "h_symbol" -> "S_4"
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 6, "o3_class" -> "S4", "order" -> 4, "schoenflies" -> "S_4"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 10, 8, 6, 4, 2},
            "setting" -> {
              <|
                "g_class" -> "C65",
                "g_index" -> 10,
                "g_symbol" -> "C_6^5",
                "h_index" -> 1,
                "h_symbol" -> "C_6"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3g",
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
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3u",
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
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 2, 4, 6, 8, 10},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 2, 4, 6, 8, 10},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 2,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C6", "order" -> 6, "schoenflies" -> "C_6"|>,
        "transversal" -> {0, 1, 12, 14}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 8, 4, 12, 22, 15},
            "setting" -> {
              <|
                "g_class" -> "C32",
                "g_index" -> 8,
                "g_symbol" -> "C_3^2",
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3g",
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
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3u",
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
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 4, 8, 12, 15, 22},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 4, 8, 12, 15, 22},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 4,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "S6", "order" -> 6, "schoenflies" -> "S_6"|>,
        "transversal" -> {0, 1, 2, 3}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 8, 4, 13, 20, 17},
            "setting" -> {
              <|
                "g_class" -> "C32",
                "g_index" -> 8,
                "g_symbol" -> "C_3^2",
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
            },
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3g",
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
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3u",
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
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1pp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1p",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 4, 8, 13, 17, 20},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 4, 8, 13, 17, 20},
          "setting" -> {
            <|
              "g_class" -> "C3",
              "g_index" -> 4,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "App", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "1E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1pp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "2E1pp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "2E1p", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1p",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "1E1p", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 4, "o3_class" -> "C3h", "order" -> 6, "schoenflies" -> "C_3h"|>,
        "transversal" -> {0, 1, 2, 3}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 9, 6, 3, 12, 13, 21, 16},
            "setting" -> {
              <|
                "g_class" -> "C43",
                "g_index" -> 9,
                "g_symbol" -> "C_4^3",
                "h_index" -> 1,
                "h_symbol" -> "C_4"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2g",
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
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4g",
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
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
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
                "irrep" -> "1E2u",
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
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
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
                "irrep" -> "1E4u",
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
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 3, 6, 9, 12, 13, 16, 21},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 3, 6, 9, 12, 13, 16, 21},
          "setting" -> {
            <|
              "g_class" -> "C4",
              "g_index" -> 3,
              "g_symbol" -> "C_4",
              "h_index" -> 1,
              "h_symbol" -> "C_4"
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2g",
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
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4g",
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
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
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
            "irrep" -> "1E2u",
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
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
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
            "irrep" -> "1E4u",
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
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 3, "o3_class" -> "C4h", "order" -> 8, "schoenflies" -> "C_4h"|>,
        "transversal" -> {0, 1, 2}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1},
            "setting" -> {
              <|
                "g_class" -> "C1211",
                "g_index" -> 11,
                "g_symbol" -> "C_12^11",
                "h_index" -> 1,
                "h_symbol" -> "C_12"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
          "setting" -> {
            <|
              "g_class" -> "C12",
              "g_index" -> 1,
              "g_symbol" -> "C_12",
              "h_index" -> 1,
              "h_symbol" -> "C_12"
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C12", "order" -> 12, "schoenflies" -> "C_12"|>,
        "transversal" -> {0, 12}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 10, 8, 6, 4, 2, 12, 13, 22, 20, 17, 15},
            "setting" -> {
              <|
                "g_class" -> "C65",
                "g_index" -> 10,
                "g_symbol" -> "C_6^5",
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3g",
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
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3u",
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
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 2,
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3g",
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
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "Au", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3u",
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
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "C6h", "order" -> 12, "schoenflies" -> "C_6h"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 10, 8, 6, 4, 2, 23, 21, 19, 18, 16, 14},
            "setting" -> {
              <|
                "g_class" -> "C65",
                "g_index" -> 10,
                "g_symbol" -> "C_6^5",
                "h_index" -> 1,
                "h_symbol" -> "C_6"
              |>,
              <|
                "g_class" -> "S1211",
                "g_index" -> 23,
                "g_symbol" -> "S_12^11",
                "h_index" -> 6,
                "h_symbol" -> "S_12"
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
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23},
          "setting" -> {
            <|
              "g_class" -> "C6",
              "g_index" -> 2,
              "g_symbol" -> "C_6",
              "h_index" -> 1,
              "h_symbol" -> "C_6"
            |>,
            <|
              "g_class" -> "S12",
              "g_index" -> 14,
              "g_symbol" -> "S_12",
              "h_index" -> 6,
              "h_symbol" -> "S_12"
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
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "B", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "A", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "2E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "1E4", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "1E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "2E3", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "2E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "1E2", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E5", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E5", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 2, "o3_class" -> "S12", "order" -> 12, "schoenflies" -> "S_12"|>,
        "transversal" -> {0, 1}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 12, 13, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14},
            "setting" -> {
              <|
                "g_class" -> "C1211",
                "g_index" -> 11,
                "g_symbol" -> "C_12^11",
                "h_index" -> 1,
                "h_symbol" -> "C_12"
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
                    "irrep" -> "Ag",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "Ag",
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
                "irrep" -> "Bg",
                "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1g",
                "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1g",
                "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2g",
                "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2g",
                "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3g",
                "terms" -> {<|"irrep" -> "2E3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3g",
                "terms" -> {<|"irrep" -> "1E3g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4g",
                "terms" -> {<|"irrep" -> "2E4g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4g",
                "terms" -> {<|"irrep" -> "1E4g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5g",
                "terms" -> {<|"irrep" -> "2E5g", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5g",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5g",
                "terms" -> {<|"irrep" -> "1E5g", "multiplicity" -> 1|>}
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
                "irrep" -> "Au",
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
                "irrep" -> "Bu",
                "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1u",
                "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1u",
                "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E2u",
                "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E2u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E2u",
                "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3u",
                "terms" -> {<|"irrep" -> "2E3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3u",
                "terms" -> {<|"irrep" -> "1E3u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E4u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E4u",
                "terms" -> {<|"irrep" -> "2E4u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E4u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E4u",
                "terms" -> {<|"irrep" -> "1E4u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5u",
                "terms" -> {<|"irrep" -> "2E5u", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5u",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5u",
                "terms" -> {<|"irrep" -> "1E5u", "multiplicity" -> 1|>}
              |>
            }
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
        "id" -> "n15",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "setting" -> {
            <|
              "g_class" -> "C12",
              "g_index" -> 1,
              "g_symbol" -> "C_12",
              "h_index" -> 1,
              "h_symbol" -> "C_12"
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
                "irrep" -> "Ag",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "Ag",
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
            "irrep" -> "Bg",
            "terms" -> {<|"irrep" -> "Bg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1g",
            "terms" -> {<|"irrep" -> "1E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1g",
            "terms" -> {<|"irrep" -> "2E1g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2g",
            "terms" -> {<|"irrep" -> "1E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2g",
            "terms" -> {<|"irrep" -> "2E2g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3g",
            "terms" -> {<|"irrep" -> "1E3g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3g",
            "terms" -> {<|"irrep" -> "2E3g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4g",
            "terms" -> {<|"irrep" -> "1E4g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4g",
            "terms" -> {<|"irrep" -> "2E4g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5g",
            "terms" -> {<|"irrep" -> "1E5g", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5g",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5g",
            "terms" -> {<|"irrep" -> "2E5g", "multiplicity" -> 1|>}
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
            "irrep" -> "Au",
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
            "irrep" -> "Bu",
            "terms" -> {<|"irrep" -> "Bu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1u",
            "terms" -> {<|"irrep" -> "1E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1u",
            "terms" -> {<|"irrep" -> "2E1u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E2u",
            "terms" -> {<|"irrep" -> "1E2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E2u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E2u",
            "terms" -> {<|"irrep" -> "2E2u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3u",
            "terms" -> {<|"irrep" -> "1E3u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3u",
            "terms" -> {<|"irrep" -> "2E3u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E4u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E4u",
            "terms" -> {<|"irrep" -> "1E4u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E4u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E4u",
            "terms" -> {<|"irrep" -> "2E4u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5u",
            "terms" -> {<|"irrep" -> "1E5u", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5u",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5u",
            "terms" -> {<|"irrep" -> "2E5u", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"index" -> 1, "o3_class" -> "C12h", "order" -> 24, "schoenflies" -> "C_12h"|>,
        "transversal" -> {0}
      |>
    },
    "embeddings_with_alternative_settings" -> 11
  |>,
  "subduction_o3" -> <|
    "J_max_tabulated" -> 20,
    "domain" -> "integer J",
    "embedding" -> <|"id" -> "C_12h/standard"|>,
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "1E1g" -> 2,
          "1E1u" -> 0,
          "1E2g" -> 2,
          "1E2u" -> 0,
          "1E3g" -> 2,
          "1E3u" -> 0,
          "1E4g" -> 2,
          "1E4u" -> 0,
          "1E5g" -> 2,
          "1E5u" -> 0,
          "2E1g" -> 2,
          "2E1u" -> 0,
          "2E2g" -> 2,
          "2E2u" -> 0,
          "2E3g" -> 2,
          "2E3u" -> 0,
          "2E4g" -> 2,
          "2E4u" -> 0,
          "2E5g" -> 2,
          "2E5u" -> 0,
          "Ag" -> 2,
          "Au" -> 0,
          "Bg" -> 2,
          "Bu" -> 0
        |>,
        "residues" -> {
          <|
            "1E1g" -> 0,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 1,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 1,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 1,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 1,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 2,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 2,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>
        },
        "table" -> {
          <|
            "1E1g" -> 0,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 1,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 1,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 1,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 1,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 1,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 1,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 1,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 1,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 1,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 1,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 1,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 1,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 2,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 2,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 1,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 2,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 2,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 2,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 2,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 2,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 2,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 2,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 2,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 3,
            "1E4u" -> 0,
            "1E5g" -> 2,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 3,
            "2E4u" -> 0,
            "2E5g" -> 2,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 3,
            "1E4u" -> 0,
            "1E5g" -> 3,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 3,
            "2E4u" -> 0,
            "2E5g" -> 3,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 2,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 3,
            "1E4u" -> 0,
            "1E5g" -> 3,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 3,
            "2E4u" -> 0,
            "2E5g" -> 3,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 4,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 3,
            "1E4u" -> 0,
            "1E5g" -> 4,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 3,
            "2E4u" -> 0,
            "2E5g" -> 4,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 4,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 3,
            "1E1u" -> 0,
            "1E2g" -> 3,
            "1E2u" -> 0,
            "1E3g" -> 3,
            "1E3u" -> 0,
            "1E4g" -> 4,
            "1E4u" -> 0,
            "1E5g" -> 4,
            "1E5u" -> 0,
            "2E1g" -> 3,
            "2E1u" -> 0,
            "2E2g" -> 3,
            "2E2u" -> 0,
            "2E3g" -> 3,
            "2E3u" -> 0,
            "2E4g" -> 4,
            "2E4u" -> 0,
            "2E5g" -> 4,
            "2E5u" -> 0,
            "Ag" -> 3,
            "Au" -> 0,
            "Bg" -> 4,
            "Bu" -> 0
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "1E1g" -> 0,
          "1E1u" -> 2,
          "1E2g" -> 0,
          "1E2u" -> 2,
          "1E3g" -> 0,
          "1E3u" -> 2,
          "1E4g" -> 0,
          "1E4u" -> 2,
          "1E5g" -> 0,
          "1E5u" -> 2,
          "2E1g" -> 0,
          "2E1u" -> 2,
          "2E2g" -> 0,
          "2E2u" -> 2,
          "2E3g" -> 0,
          "2E3u" -> 2,
          "2E4g" -> 0,
          "2E4u" -> 2,
          "2E5g" -> 0,
          "2E5u" -> 2,
          "Ag" -> 0,
          "Au" -> 2,
          "Bg" -> 0,
          "Bu" -> 2
        |>,
        "residues" -> {
          <|
            "1E1g" -> 0,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 1,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 1,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 1,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 1,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 2,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 2,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>
        },
        "table" -> {
          <|
            "1E1g" -> 0,
            "1E1u" -> 0,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 0,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 0,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 0,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 0,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 0,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 0,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 0,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 0,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 0,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 1,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 1,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 0
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 1,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 1,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 1,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 1,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 1,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 1,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 1,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 1,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 1,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 1,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 2,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 2,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 1,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 2,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 2,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 2,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 2,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 2,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 2,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 2,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 2,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 3,
            "1E5g" -> 0,
            "1E5u" -> 2,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 3,
            "2E5g" -> 0,
            "2E5u" -> 2,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 3,
            "1E5g" -> 0,
            "1E5u" -> 3,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 3,
            "2E5g" -> 0,
            "2E5u" -> 3,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 2
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 3,
            "1E5g" -> 0,
            "1E5u" -> 3,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 3,
            "2E5g" -> 0,
            "2E5u" -> 3,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 4
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 3,
            "1E5g" -> 0,
            "1E5u" -> 4,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 3,
            "2E5g" -> 0,
            "2E5u" -> 4,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 4
          |>,
          <|
            "1E1g" -> 0,
            "1E1u" -> 3,
            "1E2g" -> 0,
            "1E2u" -> 3,
            "1E3g" -> 0,
            "1E3u" -> 3,
            "1E4g" -> 0,
            "1E4u" -> 4,
            "1E5g" -> 0,
            "1E5u" -> 4,
            "2E1g" -> 0,
            "2E1u" -> 3,
            "2E2g" -> 0,
            "2E2u" -> 3,
            "2E3g" -> 0,
            "2E3u" -> 3,
            "2E4g" -> 0,
            "2E4u" -> 4,
            "2E5g" -> 0,
            "2E5u" -> 4,
            "Ag" -> 0,
            "Au" -> 3,
            "Bg" -> 0,
            "Bu" -> 4
          |>
        }
      |>
    |>,
    "period" -> 12
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "g_classes" -> 16,
      "g_classes_by_order" -> <|"1" -> 1, "12" -> 3, "2" -> 3, "24" -> 1, "3" -> 1, "4" -> 3, "6" -> 3, "8" -> 1|>,
      "o3_classes" -> 16,
      "o3_classes_by_order" -> <|"1" -> 1, "12" -> 3, "2" -> 3, "24" -> 1, "3" -> 1, "4" -> 3, "6" -> 3, "8" -> 1|>,
      "subgroups" -> 16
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
          "upper_elements" -> {0, 6}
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
          "upper_elements" -> {0, 12}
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
          "upper_elements" -> {0, 13}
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
          "upper_elements" -> {0, 4, 8}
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
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 3, 6, 9}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 6, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 6, 16, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n01",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
          "lower_symbols" -> {"E", "C_2"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 6, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n02",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 12},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 4, 8, 12, 15, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 6, 12, 13}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n03",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 13},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>},
          "lower_symbols" -> {"E", "sigma_h"},
          "upper_elements" -> {0, 4, 8, 13, 17, 20}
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
          "lower_elements" -> {0, 4, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 4, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 4, 8, 12, 15, 22}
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
          "lower_elements" -> {0, 4, 8},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2"},
          "upper_elements" -> {0, 4, 8, 13, 17, 20}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 6, 9},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_4", "C_2", "C_4^3"},
          "upper_elements" -> {0, 3, 6, 9, 12, 13, 16, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n05",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 6, 9},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_4", "C_2", "C_4^3"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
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
          "lower_elements" -> {0, 6, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_h"},
          "upper_elements" -> {0, 3, 6, 9, 12, 13, 16, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n06",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "C_2", "i", "sigma_h"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 16, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_2", "S_4", "S_4^3"},
          "upper_elements" -> {0, 3, 6, 9, 12, 13, 16, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n07",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 6, 16, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_2", "S_4", "S_4^3"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 2, 4, 6, 8, 10},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 2, 4, 6, 8, 10},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 2, 4, 6, 8, 10},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23}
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
          "lower_elements" -> {0, 4, 8, 12, 15, 22},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n10",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 4, 8, 13, 17, 20},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_3", "C_3^2", "sigma_h", "S_3", "S_3^5"},
          "upper_elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n11",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 6, 9, 12, 13, 16, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_4", "C_2", "C_4^3", "i", "sigma_h", "S_4", "S_4^3"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n15",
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_12", "C_6", "C_4", "C_3", "C_12^5", "C_2", "C_12^7", "C_3^2", "C_4^3", "C_6^5", "C_12^11"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n13",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22},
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
          "lower_symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5", "i", "sigma_h", "S_6", "S_3", "S_3^5", "S_6^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n14",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5", "S_12", "S_4", "S_12^5", "S_12^7", "S_4^3", "S_12^11"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
        |>
      |>
    },
    "nodes" -> {
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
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
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C1",
        "o3_schoenflies" -> "C_1",
        "order" -> 1
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6}|>},
          "representative" -> <|
            "class_ids" -> {"C2", "E"},
            "elements" -> {0, 6},
            "poles" -> {<|"kind" -> "none"|>, <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>},
            "symbols" -> {"E", "C_2"}
          |>
        |>,
        "id" -> "n01",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C2",
        "o3_schoenflies" -> "C_2",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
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
        "id" -> "n02",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S2",
        "o3_schoenflies" -> "C_i",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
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
        "id" -> "n03",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C1v",
        "o3_schoenflies" -> "C_s",
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 4, 8}|>},
          "representative" -> <|
            "class_ids" -> {"C3", "C32", "E"},
            "elements" -> {0, 4, 8},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_3", "C_3^2"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 8,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3",
        "o3_schoenflies" -> "C_3",
        "order" -> 3
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 3, 6, 9}|>},
          "representative" -> <|
            "class_ids" -> {"C2", "C4", "C43", "E"},
            "elements" -> {0, 3, 6, 9},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_4", "C_2", "C_4^3"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C4",
        "o3_schoenflies" -> "C_4",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6, 12, 13}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "i", "sh"},
            "elements" -> {0, 6, 12, 13},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "C_2", "i", "sigma_h"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C2h",
        "o3_schoenflies" -> "C_2h",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 6, 16, 21}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "S4", "S43"},
            "elements" -> {0, 6, 16, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_2", "S_4", "S_4^3"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S4",
        "o3_schoenflies" -> "S_4",
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 2, 4, 6, 8, 10}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C32", "C6", "C65", "E"},
            "elements" -> {0, 2, 4, 6, 8, 10},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C6",
        "o3_schoenflies" -> "C_6",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 4, 8, 12, 15, 22}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C32", "E", "S6", "S65", "i"},
            "elements" -> {0, 4, 8, 12, 15, 22},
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
        "id" -> "n09",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S6",
        "o3_schoenflies" -> "S_6",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 4, 8, 13, 17, 20}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C32", "E", "S3", "S35", "sh"},
            "elements" -> {0, 4, 8, 13, 17, 20},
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
        "id" -> "n10",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C3h",
        "o3_schoenflies" -> "C_3h",
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 6, 9, 12, 13, 16, 21}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C4", "C43", "E", "S4", "S43", "i", "sh"},
            "elements" -> {0, 3, 6, 9, 12, 13, 16, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_4", "C_2", "C_4^3", "i", "sigma_h", "S_4", "S_4^3"}
          |>
        |>,
        "id" -> "n11",
        "index" -> 3,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C4h",
        "o3_schoenflies" -> "C_4h",
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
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
            "class_ids" -> {"C12", "C1211", "C125", "C127", "C2", "C3", "C32", "C4", "C43", "C6", "C65", "E"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_12", "C_6", "C_4", "C_3", "C_12^5", "C_2", "C_12^7", "C_3^2", "C_4^3", "C_6^5", "C_12^11"}
          |>
        |>,
        "id" -> "n12",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C12",
        "o3_schoenflies" -> "C_12",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C32", "C6", "C65", "E", "S3", "S35", "S6", "S65", "i", "sh"},
            "elements" -> {0, 2, 4, 6, 8, 10, 12, 13, 15, 17, 20, 22},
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
            "symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5", "i", "sigma_h", "S_6", "S_3", "S_3^5", "S_6^5"}
          |>
        |>,
        "id" -> "n13",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C6h",
        "o3_schoenflies" -> "C_6h",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "C32", "C6", "C65", "E", "S12", "S1211", "S125", "S127", "S4", "S43"},
            "elements" -> {0, 2, 4, 6, 8, 10, 14, 16, 18, 19, 21, 23},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5", "S_12", "S_4", "S_12^5", "S_12^7", "S_4^3", "S_12^11"}
          |>
        |>,
        "id" -> "n14",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "S12",
        "o3_schoenflies" -> "S_12",
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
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
            "class_ids" -> {
              "C12",
              "C1211",
              "C125",
              "C127",
              "C2",
              "C3",
              "C32",
              "C4",
              "C43",
              "C6",
              "C65",
              "E",
              "S12",
              "S1211",
              "S125",
              "S127",
              "S3",
              "S35",
              "S4",
              "S43",
              "S6",
              "S65",
              "i",
              "sh"
            },
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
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
              "C_12",
              "C_6",
              "C_4",
              "C_3",
              "C_12^5",
              "C_2",
              "C_12^7",
              "C_3^2",
              "C_4^3",
              "C_6^5",
              "C_12^11",
              "i",
              "sigma_h",
              "S_12",
              "S_6",
              "S_4",
              "S_3",
              "S_12^5",
              "S_12^7",
              "S_3^5",
              "S_4^3",
              "S_6^5",
              "S_12^11"
            }
          |>
        |>,
        "id" -> "n15",
        "index" -> 1,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 24,
        "o3_class" -> "C12h",
        "o3_schoenflies" -> "C_12h",
        "order" -> 24
      |>
    }
  |>,
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "Ag",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "Bg",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E1g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E1g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E2g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E2g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E3g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E3g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E4g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E4g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E5g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E5g",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "Au",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "Bu",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E1u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E1u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E2u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E2u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E3u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E3u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E4u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E4u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "1E5u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 6, "2,1" -> 0, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 4, "2,2" -> 8, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "2E5u",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 19, "1,2" -> 0, "1,3" -> 46, "2,1" -> 0, "2,2" -> 58, "3,1" -> 46|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 32, "2,2" -> 58, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 19, "1,2" -> 32, "1,3" -> 46, "2,1" -> 32, "2,2" -> 58, "3,1" -> 46|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {3, 4, 2, 0, 0, 0, 0, 0, 0, 0, 2, 4, 3}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {3, 0, 6, 0, 0, 0, 0, 0, 0, 0, 2, 0, 7}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 37, "1,2" -> 0, "1,3" -> 104, "2,1" -> 0, "2,2" -> 128, "3,1" -> 104|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 68, "2,2" -> 128, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 37, "1,2" -> 68, "1,3" -> 104, "2,1" -> 68, "2,2" -> 128, "3,1" -> 104|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 12},
          "numerator" -> {5, 8, 6, 4, 2, 0, 0, 0, 2, 4, 6, 8, 5}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {5, 0, 14, 0, 6, 0, 0, 0, 2, 0, 10, 0, 13}
        |>
      |>
    |>
  }
|>;
