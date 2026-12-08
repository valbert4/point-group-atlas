(* Ih-I (I_h(I)): data/json/Ih-I.json as a Wolfram Language association. *)
(* Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2). *)
o3m = <|
  "clebsch_gordan" -> <|
    "corepresentations" -> {"A1", "T1", "T2", "G", "H"},
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1",
        "b" -> "A1",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/0/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "T1",
        "couplings" -> {
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/1/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "T2",
        "couplings" -> {
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/2/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "G",
        "couplings" -> {
          <|
            "c" -> "G",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/3/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "H",
        "couplings" -> {
          <|
            "c" -> "H",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/4/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T1",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/5/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/5/couplings/1",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 24,
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-1 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> -2, "i" -> 1, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> 2, "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 3, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T2",
        "couplings" -> {
          <|
            "N" -> (300 + -300 Exp[2 Pi I 2/5] + -300 Exp[2 Pi I 3/5]),
            "c" -> "G",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> -5 Exp[2 Pi I 3/5], "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (4 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (-3 + -11 Exp[2 Pi I/5] + -14 Exp[2 Pi I 2/5] + -7 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-2 + -4 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-3 + 4 Exp[2 Pi I/5] + 11 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> 5 Exp[2 Pi I/5], "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|"e" -> (5 + 10 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-4 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-7 + -4 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 7 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-5 + -10 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (4 + 3 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> -5 Exp[2 Pi I 2/5], "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (6 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (8 + 11 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (2 + 4 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 36,
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (4 + 2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (-2 + -2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|"e" -> (2 + -2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (-1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (Exp[2 Pi I/15] + Exp[2 Pi I 4/15]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 4/15]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "G",
        "couplings" -> {
          <|
            "N" -> (400 + -400 Exp[2 Pi I 2/5] + -400 Exp[2 Pi I 3/5]),
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (6 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 + -10 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (5 + 10 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (4 + 3 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-7 + -4 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 7 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + 4 Exp[2 Pi I/5] + 11 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 2, "k" -> 4|>,
                  <|
                    "e" -> (2 + 4 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-2 + -4 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> -5 Exp[2 Pi I 2/5], "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> 5 Exp[2 Pi I/5], "i" -> 1, "k" -> 3|>,
                  <|"e" -> -5 Exp[2 Pi I 3/5], "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (8 + 11 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + -11 Exp[2 Pi I/5] + -14 Exp[2 Pi I 2/5] + -7 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 3, "k" -> 4|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "G",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/I#/clebsch_gordan/products/7/couplings/1",
            "separation" -> "unique"
          |>,
          <|
            "N" -> (43920 + -10800 Exp[2 Pi I/15] + -23040 Exp[2 Pi I 2/15] + -23760 Exp[2 Pi I 3/15] + 104400 Exp[2 Pi I 4/15] + -46800 Exp[2 Pi I 5/15] + -57600 Exp[2 Pi I 6/15] + 70560 Exp[2 Pi I 7/15]),
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (62 + -38 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 27 Exp[2 Pi I 3/15] + 42 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (20 + -36 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + 6 Exp[2 Pi I/15] + -31 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 31 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-16 + -7 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 52 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -44 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (32 + -46 Exp[2 Pi I/15] + 31 Exp[2 Pi I 2/15] + 27 Exp[2 Pi I 3/15] + -17 Exp[2 Pi I 4/15] + -31 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (63 + -119 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 138 Exp[2 Pi I 3/15] + -73 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + 54 Exp[2 Pi I 6/15] + -33 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (8 + -19 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -37 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -21 Exp[2 Pi I 6/15] + 17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + -36 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -82 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -52 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + -68 Exp[2 Pi I/15] + 74 Exp[2 Pi I 2/15] + -54 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 85 Exp[2 Pi I 5/15] + -110 Exp[2 Pi I 6/15] + 31 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-31 + 27 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -62 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (18 + -35 Exp[2 Pi I/15] + 57 Exp[2 Pi I 2/15] + 38 Exp[2 Pi I 3/15] + -99 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-45 + -19 Exp[2 Pi I/15] + 86 Exp[2 Pi I 2/15] + -76 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + 33 Exp[2 Pi I 5/15] + -80 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (39 + -29 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 39 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -11 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (9 + 13 Exp[2 Pi I/15] + -80 Exp[2 Pi I 2/15] + 70 Exp[2 Pi I 3/15] + -50 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 60 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-25 + 86 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -85 Exp[2 Pi I 3/15] + 83 Exp[2 Pi I 4/15] + -45 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-63 + 55 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -130 Exp[2 Pi I 3/15] + 53 Exp[2 Pi I 4/15] + 47 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + -36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (24 + -6 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 52 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (57 + -91 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + 39 Exp[2 Pi I 3/15] + -84 Exp[2 Pi I 4/15] + 81 Exp[2 Pi I 5/15] + -38 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-66 + 50 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -32 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-15 + -3 Exp[2 Pi I/15] + -27 Exp[2 Pi I 2/15] + 71 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + -19 Exp[2 Pi I 5/15] + 23 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 + 41 Exp[2 Pi I/15] + -7 Exp[2 Pi I 2/15] + -55 Exp[2 Pi I 3/15] + 35 Exp[2 Pi I 4/15] + 33 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (14 + -20 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + -41 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + -36 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-53 + 62 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -103 Exp[2 Pi I 3/15] + 83 Exp[2 Pi I 4/15] + 13 Exp[2 Pi I 5/15] + -51 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + -8 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 79 Exp[2 Pi I 3/15] + -59 Exp[2 Pi I 4/15] + -50 Exp[2 Pi I 5/15] + 81 Exp[2 Pi I 6/15] + -39 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-4 + -44 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + -34 Exp[2 Pi I 3/15] + 38 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-40 + 96 Exp[2 Pi I/15] + -30 Exp[2 Pi I 2/15] + -72 Exp[2 Pi I 3/15] + 84 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (32 + -20 Exp[2 Pi I/15] + -58 Exp[2 Pi I 2/15] + 96 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 4/15] + -58 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (32 + -82 Exp[2 Pi I/15] + 42 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 44 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (26 + -6 Exp[2 Pi I/15] + -34 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 24 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-4 + -70 Exp[2 Pi I/15] + 86 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + -46 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (20 + -82 Exp[2 Pi I/15] + 90 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + -58 Exp[2 Pi I 4/15] + 102 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + -38 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-22 + 38 Exp[2 Pi I/15] + -32 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 64 Exp[2 Pi I 4/15] + -70 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-66 + 38 Exp[2 Pi I/15] + 64 Exp[2 Pi I 2/15] + -64 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-12 + 26 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -48 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 32 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -26 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 48 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -32 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (66 + -108 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + 44 Exp[2 Pi I 3/15] + -128 Exp[2 Pi I 4/15] + 114 Exp[2 Pi I 5/15] + -44 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (36 + -124 Exp[2 Pi I/15] + 55 Exp[2 Pi I 2/15] + 111 Exp[2 Pi I 3/15] + -126 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (60 + -52 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + 50 Exp[2 Pi I 3/15] + -55 Exp[2 Pi I 4/15] + 14 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 45 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-68 + 76 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -30 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (12 + -25 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 43 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -58 Exp[2 Pi I 6/15] + 48 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-36 + 54 Exp[2 Pi I/15] + -45 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 17 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -31 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (63 + -71 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 60 Exp[2 Pi I 3/15] + -69 Exp[2 Pi I 4/15] + 51 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -41 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-48 + 55 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -61 Exp[2 Pi I 3/15] + 62 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + 31 Exp[2 Pi I 6/15] + -15 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (21 + 12 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-32 + 46 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -50 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + 63 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (49 + -85 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 110 Exp[2 Pi I 3/15] + -64 Exp[2 Pi I 4/15] + -11 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (8 + -23 Exp[2 Pi I/15] + 25 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (15 + -13 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 50 Exp[2 Pi I 3/15] + -19 Exp[2 Pi I 4/15] + -55 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|
                    "e" -> (-25 + 7 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -29 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 44 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + -21 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (7 + -34 Exp[2 Pi I/15] + 62 Exp[2 Pi I 2/15] + -39 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 27 Exp[2 Pi I 5/15] + -39 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + 23 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + -60 Exp[2 Pi I 3/15] + 103 Exp[2 Pi I 4/15] + -39 Exp[2 Pi I 5/15] + -66 Exp[2 Pi I 6/15] + 62 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-46 + 4 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -42 Exp[2 Pi I 4/15] + 19 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -48 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (31 + -69 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 21 Exp[2 Pi I 5/15] + -50 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-64 + 56 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -140 Exp[2 Pi I 3/15] + 102 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 5/15] + -100 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (19 + -11 Exp[2 Pi I/15] + 45 Exp[2 Pi I 2/15] + -75 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + -55 Exp[2 Pi I 6/15] + 17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (51 + -93 Exp[2 Pi I/15] + 15 Exp[2 Pi I 2/15] + 43 Exp[2 Pi I 3/15] + -49 Exp[2 Pi I 4/15] + 35 Exp[2 Pi I 5/15] + 36 Exp[2 Pi I 6/15] + -53 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-14 + 52 Exp[2 Pi I/15] + 17 Exp[2 Pi I 2/15] + -65 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 5/15] + 44 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-15 + 40 Exp[2 Pi I/15] + -49 Exp[2 Pi I 2/15] + 31 Exp[2 Pi I 3/15] + -49 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 79 Exp[2 Pi I 6/15] + -71 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (18 + -44 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + -42 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -31 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "H",
        "couplings" -> {
          <|
            "N" -> 40,
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 5|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 5|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 3, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 5|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> -2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 3, "k" -> 3|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 3, "k" -> 5|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 5|>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 60,
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (2 + -2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (4 + 2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 5|>,
                  <|"e" -> (Exp[2 Pi I/15] + Exp[2 Pi I 4/15]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 + -2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|"e" -> (-2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 4/15]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (-1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 5|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (54900 + -13500 Exp[2 Pi I/15] + -28800 Exp[2 Pi I 2/15] + -29700 Exp[2 Pi I 3/15] + 130500 Exp[2 Pi I 4/15] + -58500 Exp[2 Pi I 5/15] + -72000 Exp[2 Pi I 6/15] + 88200 Exp[2 Pi I 7/15]),
            "c" -> "G",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (-1 + 23 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + -60 Exp[2 Pi I 3/15] + 103 Exp[2 Pi I 4/15] + -39 Exp[2 Pi I 5/15] + -66 Exp[2 Pi I 6/15] + 62 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (12 + -25 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 43 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -58 Exp[2 Pi I 6/15] + 48 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (32 + -82 Exp[2 Pi I/15] + 42 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 44 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-63 + 55 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -130 Exp[2 Pi I 3/15] + 53 Exp[2 Pi I 4/15] + 47 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + -36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-16 + -7 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 52 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -44 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (19 + -11 Exp[2 Pi I/15] + 45 Exp[2 Pi I 2/15] + -75 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + -55 Exp[2 Pi I 6/15] + 17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (21 + 12 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + 38 Exp[2 Pi I/15] + -32 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 64 Exp[2 Pi I 4/15] + -70 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-15 + -3 Exp[2 Pi I/15] + -27 Exp[2 Pi I 2/15] + 71 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + -19 Exp[2 Pi I 5/15] + 23 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + -36 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -82 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -52 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (18 + -44 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + -42 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -31 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (15 + -13 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 50 Exp[2 Pi I 3/15] + -19 Exp[2 Pi I 4/15] + -55 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (66 + -108 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + 44 Exp[2 Pi I 3/15] + -128 Exp[2 Pi I 4/15] + 114 Exp[2 Pi I 5/15] + -44 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + -8 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 79 Exp[2 Pi I 3/15] + -59 Exp[2 Pi I 4/15] + -50 Exp[2 Pi I 5/15] + 81 Exp[2 Pi I 6/15] + -39 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-45 + -19 Exp[2 Pi I/15] + 86 Exp[2 Pi I 2/15] + -76 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + 33 Exp[2 Pi I 5/15] + -80 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (7 + -34 Exp[2 Pi I/15] + 62 Exp[2 Pi I 2/15] + -39 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 27 Exp[2 Pi I 5/15] + -39 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-68 + 76 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -30 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (32 + -20 Exp[2 Pi I/15] + -58 Exp[2 Pi I 2/15] + 96 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 4/15] + -58 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-25 + 86 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -85 Exp[2 Pi I 3/15] + 83 Exp[2 Pi I 4/15] + -45 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + 6 Exp[2 Pi I/15] + -31 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 31 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-64 + 56 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -140 Exp[2 Pi I 3/15] + 102 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 5/15] + -100 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-48 + 55 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -61 Exp[2 Pi I 3/15] + 62 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + 31 Exp[2 Pi I 6/15] + -15 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (20 + -82 Exp[2 Pi I/15] + 90 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + -58 Exp[2 Pi I 4/15] + 102 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + -38 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-66 + 50 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -32 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (8 + -19 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -37 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -21 Exp[2 Pi I 6/15] + 17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-15 + 40 Exp[2 Pi I/15] + -49 Exp[2 Pi I 2/15] + 31 Exp[2 Pi I 3/15] + -49 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 79 Exp[2 Pi I 6/15] + -71 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (8 + -23 Exp[2 Pi I/15] + 25 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -26 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 48 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -32 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-53 + 62 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -103 Exp[2 Pi I 3/15] + 83 Exp[2 Pi I 4/15] + 13 Exp[2 Pi I 5/15] + -51 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + -35 Exp[2 Pi I/15] + 57 Exp[2 Pi I 2/15] + 38 Exp[2 Pi I 3/15] + -99 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-1 + -21 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (60 + -52 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + 50 Exp[2 Pi I 3/15] + -55 Exp[2 Pi I 4/15] + 14 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 45 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-40 + 96 Exp[2 Pi I/15] + -30 Exp[2 Pi I 2/15] + -72 Exp[2 Pi I 3/15] + 84 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 13 Exp[2 Pi I/15] + -80 Exp[2 Pi I 2/15] + 70 Exp[2 Pi I 3/15] + -50 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 60 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (20 + -36 Exp[2 Pi I/15] + 34 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (31 + -69 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 21 Exp[2 Pi I 5/15] + -50 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (63 + -71 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 60 Exp[2 Pi I 3/15] + -69 Exp[2 Pi I 4/15] + 51 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -41 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -70 Exp[2 Pi I/15] + 86 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + -46 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (57 + -91 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + 39 Exp[2 Pi I 3/15] + -84 Exp[2 Pi I 4/15] + 81 Exp[2 Pi I 5/15] + -38 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (63 + -119 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 138 Exp[2 Pi I 3/15] + -73 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + 54 Exp[2 Pi I 6/15] + -33 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-14 + 52 Exp[2 Pi I/15] + 17 Exp[2 Pi I 2/15] + -65 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 5/15] + 44 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (49 + -85 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 110 Exp[2 Pi I 3/15] + -64 Exp[2 Pi I 4/15] + -11 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-12 + 26 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -48 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 32 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (14 + -20 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + -41 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + -36 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-31 + 27 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -62 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-25 + 7 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -29 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 44 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (36 + -124 Exp[2 Pi I/15] + 55 Exp[2 Pi I 2/15] + 111 Exp[2 Pi I 3/15] + -126 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -44 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + -34 Exp[2 Pi I 3/15] + 38 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (39 + -29 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 39 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -11 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (62 + -38 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 27 Exp[2 Pi I 3/15] + 42 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-46 + 4 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -42 Exp[2 Pi I 4/15] + 19 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -48 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-36 + 54 Exp[2 Pi I/15] + -45 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 17 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -31 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (26 + -6 Exp[2 Pi I/15] + -34 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 24 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (24 + -6 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 52 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (32 + -46 Exp[2 Pi I/15] + 31 Exp[2 Pi I 2/15] + 27 Exp[2 Pi I 3/15] + -17 Exp[2 Pi I 4/15] + -31 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (51 + -93 Exp[2 Pi I/15] + 15 Exp[2 Pi I 2/15] + 43 Exp[2 Pi I 3/15] + -49 Exp[2 Pi I 4/15] + 35 Exp[2 Pi I 5/15] + 36 Exp[2 Pi I 6/15] + -53 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-32 + 46 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -50 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + 63 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-66 + 38 Exp[2 Pi I/15] + 64 Exp[2 Pi I 2/15] + -64 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + 41 Exp[2 Pi I/15] + -7 Exp[2 Pi I 2/15] + -55 Exp[2 Pi I 3/15] + 35 Exp[2 Pi I 4/15] + 33 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + -68 Exp[2 Pi I/15] + 74 Exp[2 Pi I 2/15] + -54 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 85 Exp[2 Pi I 5/15] + -110 Exp[2 Pi I 6/15] + 31 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "H",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/I#/clebsch_gordan/products/8/couplings/3",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "T2",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/9/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/9/couplings/1",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 24,
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (1 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> -2, "i" -> 1, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> 2, "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 3, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "G",
        "couplings" -> {
          <|
            "N" -> (400 + -400 Exp[2 Pi I 2/5] + -400 Exp[2 Pi I 3/5]),
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (4 + 3 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-7 + -4 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 7 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + 4 Exp[2 Pi I/5] + 11 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> -5 Exp[2 Pi I 2/5], "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> 5 Exp[2 Pi I/5], "i" -> 3, "k" -> 3|>,
                  <|"e" -> -5 Exp[2 Pi I 3/5], "i" -> 3, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (6 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 2, "k" -> 4|>,
                  <|
                    "e" -> (8 + 11 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + -11 Exp[2 Pi I/5] + -14 Exp[2 Pi I 2/5] + -7 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 + -10 Exp[2 Pi I/5] + -10 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (5 + 10 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (2 + 4 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -3 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-2 + -4 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5] + -5 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5]), "i" -> 3, "k" -> 4|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "G",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/I#/clebsch_gordan/products/10/couplings/1",
            "separation" -> "unique"
          |>,
          <|
            "N" -> (18720 + 10800 Exp[2 Pi I/15] + -41040 Exp[2 Pi I 2/15] + 5040 Exp[2 Pi I 3/15] + 61200 Exp[2 Pi I 4/15] + -36000 Exp[2 Pi I 5/15] + -25200 Exp[2 Pi I 6/15] + 30960 Exp[2 Pi I 7/15]),
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (22 + -3 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -36 Exp[2 Pi I/15] + 19 Exp[2 Pi I 2/15] + 13 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (9 + 11 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + 46 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-11 + -7 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (12 + -6 Exp[2 Pi I/15] + -19 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-22 + 26 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -32 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (23 + 6 Exp[2 Pi I/15] + -61 Exp[2 Pi I 2/15] + 43 Exp[2 Pi I 3/15] + 17 Exp[2 Pi I 4/15] + -34 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (2 + 14 Exp[2 Pi I/15] + -49 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 58 Exp[2 Pi I 4/15] + -71 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-32 + 27 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -39 Exp[2 Pi I 3/15] + -34 Exp[2 Pi I 4/15] + 25 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -29 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-16 + 12 Exp[2 Pi I/15] + -17 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 43 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + -40 Exp[2 Pi I 6/15] + 41 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-32 + 55 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + -67 Exp[2 Pi I 3/15] + 91 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -70 Exp[2 Pi I 6/15] + 50 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + 31 Exp[2 Pi I/15] + -19 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + -5 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-6 + -19 Exp[2 Pi I/15] + 60 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -61 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + -17 Exp[2 Pi I/15] + 15 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + -41 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (15 + -9 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + 40 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (32 + -30 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + 75 Exp[2 Pi I 3/15] + -27 Exp[2 Pi I 4/15] + -38 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-21 + 54 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -79 Exp[2 Pi I 3/15] + 62 Exp[2 Pi I 4/15] + 35 Exp[2 Pi I 5/15] + -52 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-13 + -11 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + -31 Exp[2 Pi I 3/15] + -34 Exp[2 Pi I 4/15] + 36 Exp[2 Pi I 5/15] + 7 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (4 + 20 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -11 Exp[2 Pi I 3/15] + 37 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -13 Exp[2 Pi I 6/15] + -7 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-5 + -13 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 21 Exp[2 Pi I 3/15] + -15 Exp[2 Pi I 4/15] + -34 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -39 Exp[2 Pi I 6/15] + 30 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (24 + -40 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + 29 Exp[2 Pi I 3/15] + -64 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + -19 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-13 + 27 Exp[2 Pi I/15] + -5 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -17 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + -7 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-11 + -13 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-14 + -4 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-10 + 26 Exp[2 Pi I/15] + -30 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + 74 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 44 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 + -38 Exp[2 Pi I 2/15] + 16 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (22 + -32 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -40 Exp[2 Pi I 4/15] + 54 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + -22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (6 + 14 Exp[2 Pi I/15] + -54 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + 30 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (16 + -40 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 8 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-22 + 58 Exp[2 Pi I/15] + -42 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + 74 Exp[2 Pi I 4/15] + -40 Exp[2 Pi I 5/15] + -18 Exp[2 Pi I 6/15] + 46 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-16 + 18 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -14 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-22 + 66 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + 28 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -16 Exp[2 Pi I/15] + -38 Exp[2 Pi I 2/15] + 68 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -62 Exp[2 Pi I 5/15] + 40 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (16 + -18 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 14 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (6 + 31 Exp[2 Pi I/15] + -15 Exp[2 Pi I 2/15] + -44 Exp[2 Pi I 3/15] + 34 Exp[2 Pi I 4/15] + 34 Exp[2 Pi I 5/15] + -33 Exp[2 Pi I 6/15] + -11 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-20 + 38 Exp[2 Pi I/15] + -51 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 60 Exp[2 Pi I 4/15] + -46 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + 21 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 38 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-23 + -15 Exp[2 Pi I/15] + 44 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -57 Exp[2 Pi I 4/15] + 17 Exp[2 Pi I 5/15] + 27 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + 24 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + 25 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (28 + -16 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 40 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-13 + -20 Exp[2 Pi I/15] + 49 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -43 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -5 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (26 + -38 Exp[2 Pi I/15] + -27 Exp[2 Pi I 2/15] + 84 Exp[2 Pi I 3/15] + -30 Exp[2 Pi I 4/15] + -59 Exp[2 Pi I 5/15] + 44 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + 11 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -25 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + 13 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (24 + -20 Exp[2 Pi I/15] + -15 Exp[2 Pi I 2/15] + 25 Exp[2 Pi I 3/15] + -29 Exp[2 Pi I 4/15] + 19 Exp[2 Pi I 5/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-32 + 27 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -45 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + 7 Exp[2 Pi I/15] + -35 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 31 Exp[2 Pi I 4/15] + -40 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|
                    "e" -> (-20 + 7 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (9 + -11 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + -17 Exp[2 Pi I 5/15] + -29 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-23 + Exp[2 Pi I/15] + 47 Exp[2 Pi I 2/15] + -54 Exp[2 Pi I 3/15] + 11 Exp[2 Pi I 4/15] + 27 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + 18 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 53 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 4 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -60 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-9 + 41 Exp[2 Pi I/15] + -35 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + -25 Exp[2 Pi I 6/15] + 23 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -14 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + -33 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-31 + 9 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 33 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + -25 Exp[2 Pi I 6/15] + 37 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (21 + -3 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 53 Exp[2 Pi I 3/15] + -29 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + 31 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (26 + -18 Exp[2 Pi I/15] + -58 Exp[2 Pi I 2/15] + 75 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -67 Exp[2 Pi I 5/15] + 34 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (5 + 15 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 46 Exp[2 Pi I 4/15] + -31 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + 29 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + -19 Exp[2 Pi I/15] + 32 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -80 Exp[2 Pi I 4/15] + 28 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "H",
        "couplings" -> {
          <|
            "N" -> 60,
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (2 + -2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (4 + 2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (-1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 4/15]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (Exp[2 Pi I/15] + Exp[2 Pi I 4/15]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 + -2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> (-2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 4/15]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-2 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (-1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|"e" -> (-2 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 5|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 40,
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + -2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 5|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 5|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 3, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 5|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> -2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 3, "k" -> 3|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 3, "k" -> 5|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> (2 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> 2, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 5|>,
                  <|"e" -> (2 + 2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -2, "i" -> 2, "k" -> 3|>,
                  <|"e" -> -2 Exp[2 Pi I/3], "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (23400 + 13500 Exp[2 Pi I/15] + -51300 Exp[2 Pi I 2/15] + 6300 Exp[2 Pi I 3/15] + 76500 Exp[2 Pi I 4/15] + -45000 Exp[2 Pi I 5/15] + -31500 Exp[2 Pi I 6/15] + 38700 Exp[2 Pi I 7/15]),
            "c" -> "G",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (4 + 18 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 53 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-23 + -15 Exp[2 Pi I/15] + 44 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -57 Exp[2 Pi I 4/15] + 17 Exp[2 Pi I 5/15] + 27 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (22 + -32 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -40 Exp[2 Pi I 4/15] + 54 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + -22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (32 + -30 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + 75 Exp[2 Pi I 3/15] + -27 Exp[2 Pi I 4/15] + -38 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-11 + -7 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-31 + 9 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 33 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + -25 Exp[2 Pi I 6/15] + 37 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (26 + -38 Exp[2 Pi I/15] + -27 Exp[2 Pi I 2/15] + 84 Exp[2 Pi I 3/15] + -30 Exp[2 Pi I 4/15] + -59 Exp[2 Pi I 5/15] + 44 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + 58 Exp[2 Pi I/15] + -42 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + 74 Exp[2 Pi I 4/15] + -40 Exp[2 Pi I 5/15] + -18 Exp[2 Pi I 6/15] + 46 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-5 + -13 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 21 Exp[2 Pi I 3/15] + -15 Exp[2 Pi I 4/15] + -34 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (2 + 14 Exp[2 Pi I/15] + -49 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 58 Exp[2 Pi I 4/15] + -71 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + -19 Exp[2 Pi I/15] + 32 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -80 Exp[2 Pi I 4/15] + 28 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (5 + 7 Exp[2 Pi I/15] + -35 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 31 Exp[2 Pi I 4/15] + -40 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (16 + -18 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 14 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-11 + -13 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 + 31 Exp[2 Pi I/15] + -19 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + -5 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-23 + Exp[2 Pi I/15] + 47 Exp[2 Pi I 2/15] + -54 Exp[2 Pi I 3/15] + 11 Exp[2 Pi I 4/15] + 27 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-3 + 21 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 38 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 + -38 Exp[2 Pi I 2/15] + 16 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (15 + -9 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + 40 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 11 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + 46 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-4 + -14 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + -33 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-13 + -20 Exp[2 Pi I/15] + 49 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -43 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -5 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 8 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + 20 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -11 Exp[2 Pi I 3/15] + 37 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -13 Exp[2 Pi I 6/15] + -7 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (23 + 6 Exp[2 Pi I/15] + -61 Exp[2 Pi I 2/15] + 43 Exp[2 Pi I 3/15] + 17 Exp[2 Pi I 4/15] + -34 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (5 + 15 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 46 Exp[2 Pi I 4/15] + -31 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + 29 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-32 + 27 Exp[2 Pi I/15] + 35 Exp[2 Pi I 2/15] + -45 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -16 Exp[2 Pi I/15] + -38 Exp[2 Pi I 2/15] + 68 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -62 Exp[2 Pi I 5/15] + 40 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-13 + 27 Exp[2 Pi I/15] + -5 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -17 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + -7 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-32 + 55 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + -67 Exp[2 Pi I 3/15] + 91 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -70 Exp[2 Pi I 6/15] + 50 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (9 + -11 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + -17 Exp[2 Pi I 5/15] + -29 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-20 + 38 Exp[2 Pi I/15] + -51 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 60 Exp[2 Pi I 4/15] + -46 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 26 Exp[2 Pi I/15] + -30 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + 74 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + 44 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + -17 Exp[2 Pi I/15] + 15 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + -41 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + -36 Exp[2 Pi I/15] + 19 Exp[2 Pi I 2/15] + 13 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-9 + 41 Exp[2 Pi I/15] + -35 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + -25 Exp[2 Pi I 6/15] + 23 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (28 + -16 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 40 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (16 + -40 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-13 + -11 Exp[2 Pi I/15] + 37 Exp[2 Pi I 2/15] + -31 Exp[2 Pi I 3/15] + -34 Exp[2 Pi I 4/15] + 36 Exp[2 Pi I 5/15] + 7 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + 26 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -32 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (26 + -18 Exp[2 Pi I/15] + -58 Exp[2 Pi I 2/15] + 75 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -67 Exp[2 Pi I 5/15] + 34 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (24 + -20 Exp[2 Pi I/15] + -15 Exp[2 Pi I 2/15] + 25 Exp[2 Pi I 3/15] + -29 Exp[2 Pi I 4/15] + 19 Exp[2 Pi I 5/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + 66 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + 28 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (24 + -40 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + 29 Exp[2 Pi I 3/15] + -64 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + -19 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-16 + 12 Exp[2 Pi I/15] + -17 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 43 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + -40 Exp[2 Pi I 6/15] + 41 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-20 + 7 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (6 + 31 Exp[2 Pi I/15] + -15 Exp[2 Pi I 2/15] + -44 Exp[2 Pi I 3/15] + 34 Exp[2 Pi I 4/15] + 34 Exp[2 Pi I 5/15] + -33 Exp[2 Pi I 6/15] + -11 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-14 + -4 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + -19 Exp[2 Pi I/15] + 60 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -61 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + 15 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (22 + -3 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (9 + 4 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -60 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + 24 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 22 Exp[2 Pi I 4/15] + 25 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + 14 Exp[2 Pi I/15] + -54 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + 30 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-21 + 54 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -79 Exp[2 Pi I 3/15] + 62 Exp[2 Pi I 4/15] + 35 Exp[2 Pi I 5/15] + -52 Exp[2 Pi I 6/15] + 22 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (12 + -6 Exp[2 Pi I/15] + -19 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (21 + -3 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 53 Exp[2 Pi I 3/15] + -29 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + 31 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + 11 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -25 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + 13 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-16 + 18 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -14 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 25 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -39 Exp[2 Pi I 6/15] + 30 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-32 + 27 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -39 Exp[2 Pi I 3/15] + -34 Exp[2 Pi I 4/15] + 25 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -29 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "H",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/I#/clebsch_gordan/products/11/couplings/3",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "G",
        "b" -> "G",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/12/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> (200 + 100 Exp[2 Pi I 2/5] + 100 Exp[2 Pi I 3/5]),
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (4 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (2 + 4 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + -4 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-4 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (2 + 4 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + -4 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (6 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 2
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 3/5]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 1|>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 3/5]), "i" -> 4, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 2
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (100 + -100 Exp[2 Pi I 2/5] + -100 Exp[2 Pi I 3/5]),
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-5 + -5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (5 + 5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-5 Exp[2 Pi I/5] + -5 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 4|>,
                  <|"e" -> (5 Exp[2 Pi I/5] + 5 Exp[2 Pi I 2/5]), "i" -> 4, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + -6 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-3 + -6 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + 6 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + 2 Exp[2 Pi I/5] + -2 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (3 + 6 Exp[2 Pi I/5] + 4 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + -2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "G",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/12/couplings/3",
            "separation" -> "unique"
          |>,
          <|
            "N" -> (3060 + 720 Exp[2 Pi I 3/15] + -1440 Exp[2 Pi I 4/15] + 720 Exp[2 Pi I 5/15] + 720 Exp[2 Pi I 6/15] + -1440 Exp[2 Pi I 7/15]),
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (18 + -10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (4 + -3 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 5 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 9 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (4 + -3 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (20 + -10 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 16 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (8 + -1 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-10 + 5 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 9 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-16 + 2 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 14 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + 5 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (8 + -1 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-9 + 5 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-8 + 6 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-6 + -14 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + 7 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-5 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + 7 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-13 + 3 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-5 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (26 + -6 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + 7 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 7 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-13 + 3 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (3 + 7 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 7 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (12 + -14 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-12 + -8 Exp[2 Pi I/15] + -12 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -4 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + -4 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + -4 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (12 + 8 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + -8 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + -4 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-8 + 16 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + 4 Exp[2 Pi I/15] + 6 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (4 + -8 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + 4 Exp[2 Pi I/15] + 6 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-20 + 8 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (18 + -10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (5 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + 5 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 5 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + 5 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (20 + -10 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 16 Exp[2 Pi I 3/15] + -14 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-10 + 5 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-9 + -6 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (4 + -6 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + 5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 6 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-9 + 5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-10 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -10 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|
                    "e" -> (6 + -6 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-8 + -5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -7 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + 5 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-8 + -5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -7 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + -10 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + 3 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + 5 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + 5 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + -6 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -10 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + 3 Exp[2 Pi I/15] + 7 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + 3 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + 5 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-3 + 3 Exp[2 Pi I/15] + 7 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (16 + 10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "G",
        "b" -> "H",
        "couplings" -> {
          <|
            "N" -> (325200 + 18000 Exp[2 Pi I/15] + -56400 Exp[2 Pi I 2/15] + 134400 Exp[2 Pi I 3/15] + -174000 Exp[2 Pi I 4/15] + 78000 Exp[2 Pi I 5/15] + 96000 Exp[2 Pi I 6/15] + -212400 Exp[2 Pi I 7/15]),
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (130 + 38 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 69 Exp[2 Pi I 3/15] + -42 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 66 Exp[2 Pi I 6/15] + -71 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (84 + 29 Exp[2 Pi I/15] + -50 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + -39 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 58 Exp[2 Pi I 6/15] + -64 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (34 + 44 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -38 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-114 + 124 Exp[2 Pi I/15] + 110 Exp[2 Pi I 2/15] + -15 Exp[2 Pi I 3/15] + 126 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 181 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-62 + -7 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -44 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (11 + 36 Exp[2 Pi I/15] + -23 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + 39 Exp[2 Pi I 6/15] + 35 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-45 + -13 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + 50 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (50 + -96 Exp[2 Pi I/15] + -50 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + -84 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + -114 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + 52 Exp[2 Pi I/15] + 100 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 55 Exp[2 Pi I 4/15] + -14 Exp[2 Pi I 5/15] + -15 Exp[2 Pi I 6/15] + 69 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 + 21 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (33 + -6 Exp[2 Pi I/15] + -52 Exp[2 Pi I 2/15] + 34 Exp[2 Pi I 3/15] + -31 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + -62 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (103 + -86 Exp[2 Pi I/15] + -62 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -83 Exp[2 Pi I 4/15] + 45 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -93 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (58 + 20 Exp[2 Pi I/15] + 38 Exp[2 Pi I 2/15] + 64 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 4/15] + 58 Exp[2 Pi I 5/15] + 34 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-25 + -76 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -13 Exp[2 Pi I 4/15] + 30 Exp[2 Pi I 5/15] + -60 Exp[2 Pi I 6/15] + -36 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-19 + 34 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -38 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 61 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (21 + 7 Exp[2 Pi I/15] + -17 Exp[2 Pi I 2/15] + 45 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 44 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-57 + -55 Exp[2 Pi I/15] + -89 Exp[2 Pi I 2/15] + -77 Exp[2 Pi I 3/15] + -53 Exp[2 Pi I 4/15] + -47 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-12 + 82 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -44 Exp[2 Pi I 5/15] + 36 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (63 + 25 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + 35 Exp[2 Pi I 3/15] + -43 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + -9 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (141 + -23 Exp[2 Pi I/15] + -41 Exp[2 Pi I 2/15] + 43 Exp[2 Pi I 3/15] + -103 Exp[2 Pi I 4/15] + 39 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -106 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (46 + 46 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 17 Exp[2 Pi I 4/15] + 31 Exp[2 Pi I 5/15] + 55 Exp[2 Pi I 6/15] + 48 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (51 + 6 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -22 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (34 + 6 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-24 + -54 Exp[2 Pi I/15] + -48 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -17 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + -23 Exp[2 Pi I 6/15] + -62 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-107 + -4 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -52 Exp[2 Pi I 3/15] + 42 Exp[2 Pi I 4/15] + -19 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 72 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (19 + 119 Exp[2 Pi I/15] + 40 Exp[2 Pi I 2/15] + 65 Exp[2 Pi I 3/15] + 73 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + 100 Exp[2 Pi I 6/15] + 57 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-108 + 91 Exp[2 Pi I/15] + 92 Exp[2 Pi I 2/15] + -45 Exp[2 Pi I 3/15] + 84 Exp[2 Pi I 4/15] + -81 Exp[2 Pi I 5/15] + -31 Exp[2 Pi I 6/15] + 121 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-76 + 70 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 46 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + 132 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-57 + 71 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + 69 Exp[2 Pi I 4/15] + -51 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + 47 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (12 + 69 Exp[2 Pi I/15] + 16 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -21 Exp[2 Pi I 5/15] + 21 Exp[2 Pi I 6/15] + 33 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (64 + 19 Exp[2 Pi I/15] + -35 Exp[2 Pi I 2/15] + 15 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 50 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (18 + -50 Exp[2 Pi I/15] + -34 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + 32 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + -15 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-140 + 82 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + -94 Exp[2 Pi I 3/15] + 58 Exp[2 Pi I 4/15] + -102 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 148 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (66 + -55 Exp[2 Pi I/15] + -77 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -62 Exp[2 Pi I 4/15] + 52 Exp[2 Pi I 5/15] + 38 Exp[2 Pi I 6/15] + -48 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-8 + -56 Exp[2 Pi I/15] + -84 Exp[2 Pi I 2/15] + -38 Exp[2 Pi I 3/15] + -102 Exp[2 Pi I 4/15] + -46 Exp[2 Pi I 5/15] + -54 Exp[2 Pi I 6/15] + -67 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-144 + 36 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + -50 Exp[2 Pi I 3/15] + 82 Exp[2 Pi I 4/15] + -59 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 108 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-36 + 3 Exp[2 Pi I/15] + 27 Exp[2 Pi I 2/15] + 31 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + 19 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (112 + -38 Exp[2 Pi I/15] + -38 Exp[2 Pi I 2/15] + 62 Exp[2 Pi I 3/15] + -64 Exp[2 Pi I 4/15] + 70 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -96 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (90 + -12 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + 29 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + -52 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + 11 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -57 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + -59 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-66 + 68 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + -53 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -85 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 73 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (7 + -41 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + -35 Exp[2 Pi I 4/15] + -33 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-24 + -38 Exp[2 Pi I/15] + -44 Exp[2 Pi I 2/15] + -46 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-100 + -46 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -55 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + -63 Exp[2 Pi I 5/15] + -81 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-33 + 93 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 49 Exp[2 Pi I 4/15] + -35 Exp[2 Pi I 5/15] + 80 Exp[2 Pi I 6/15] + 64 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-116 + -27 Exp[2 Pi I/15] + 48 Exp[2 Pi I 2/15] + -30 Exp[2 Pi I 3/15] + 62 Exp[2 Pi I 4/15] + -23 Exp[2 Pi I 5/15] + -79 Exp[2 Pi I 6/15] + 70 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + 20 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -25 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-18 + -26 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -32 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-4 + 85 Exp[2 Pi I/15] + 52 Exp[2 Pi I 2/15] + 46 Exp[2 Pi I 3/15] + 64 Exp[2 Pi I 4/15] + 11 Exp[2 Pi I 5/15] + 51 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-49 + -52 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -77 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + -23 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 29 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-105 + 35 Exp[2 Pi I/15] + 109 Exp[2 Pi I 2/15] + -61 Exp[2 Pi I 3/15] + 99 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + -44 Exp[2 Pi I 6/15] + 156 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (17 + -62 Exp[2 Pi I/15] + -80 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + -83 Exp[2 Pi I 4/15] + -13 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -78 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (18 + 26 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 32 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (43 + 23 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + 23 Exp[2 Pi I 3/15] + -13 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + 36 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-63 + -40 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + 49 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-53 + 19 Exp[2 Pi I/15] + -7 Exp[2 Pi I 2/15] + -51 Exp[2 Pi I 3/15] + -25 Exp[2 Pi I 4/15] + -33 Exp[2 Pi I 5/15] + -36 Exp[2 Pi I 6/15] + 61 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-15 + 8 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + 59 Exp[2 Pi I 4/15] + 50 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 33 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-176 + 108 Exp[2 Pi I/15] + 84 Exp[2 Pi I 2/15] + -84 Exp[2 Pi I 3/15] + 128 Exp[2 Pi I 4/15] + -114 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 174 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (51 + 13 Exp[2 Pi I/15] + 31 Exp[2 Pi I 2/15] + 31 Exp[2 Pi I 3/15] + 19 Exp[2 Pi I 4/15] + 55 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + 9 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (85 + 44 Exp[2 Pi I/15] + -56 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -25 Exp[2 Pi I 4/15] + 42 Exp[2 Pi I 5/15] + 110 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (193200 + -18000 Exp[2 Pi I/15] + -50400 Exp[2 Pi I 2/15] + 110400 Exp[2 Pi I 3/15] + -102000 Exp[2 Pi I 4/15] + 60000 Exp[2 Pi I 5/15] + 42000 Exp[2 Pi I 6/15] + -170400 Exp[2 Pi I 7/15]),
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (80 + 3 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 54 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -61 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-126 + 19 Exp[2 Pi I/15] + 45 Exp[2 Pi I 2/15] + -71 Exp[2 Pi I 3/15] + 61 Exp[2 Pi I 4/15] + -59 Exp[2 Pi I 5/15] + -27 Exp[2 Pi I 6/15] + 121 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-16 + 4 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -16 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + 38 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + -31 Exp[2 Pi I/15] + -45 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + -34 Exp[2 Pi I 4/15] + -34 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -49 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + -7 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -17 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-14 + 36 Exp[2 Pi I/15] + 20 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 34 Exp[2 Pi I 6/15] + 45 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (40 + 17 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + 41 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 15 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (90 + -26 Exp[2 Pi I/15] + -30 Exp[2 Pi I 2/15] + 52 Exp[2 Pi I 3/15] + -74 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -104 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (86 + -38 Exp[2 Pi I/15] + -60 Exp[2 Pi I 2/15] + 45 Exp[2 Pi I 3/15] + -60 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + -111 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (50 + 11 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + 42 Exp[2 Pi I 3/15] + -24 Exp[2 Pi I 4/15] + 17 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + -49 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (73 + -11 Exp[2 Pi I/15] + -47 Exp[2 Pi I 2/15] + 54 Exp[2 Pi I 3/15] + -46 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + 29 Exp[2 Pi I 6/15] + -82 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (33 + 9 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + 53 Exp[2 Pi I 3/15] + -13 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -38 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (98 + -12 Exp[2 Pi I 2/15] + 64 Exp[2 Pi I 3/15] + -48 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + 34 Exp[2 Pi I 6/15] + -86 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (15 + -21 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + -38 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -5 Exp[2 Pi I 6/15] + -46 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-39 + -1 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + -43 Exp[2 Pi I 3/15] + -11 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + 36 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-9 + 7 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + 7 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (43 + 30 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + 48 Exp[2 Pi I 3/15] + 27 Exp[2 Pi I 4/15] + 38 Exp[2 Pi I 5/15] + 33 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-72 + 32 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -40 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -54 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 62 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-97 + 15 Exp[2 Pi I/15] + 25 Exp[2 Pi I 2/15] + -75 Exp[2 Pi I 3/15] + 57 Exp[2 Pi I 4/15] + -17 Exp[2 Pi I 5/15] + -15 Exp[2 Pi I 6/15] + 101 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (81 + -18 Exp[2 Pi I/15] + -31 Exp[2 Pi I 2/15] + 38 Exp[2 Pi I 3/15] + -53 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + -81 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (21 + 6 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 15 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + 25 Exp[2 Pi I 6/15] + -37 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (6 + -54 Exp[2 Pi I/15] + -40 Exp[2 Pi I 2/15] + -17 Exp[2 Pi I 3/15] + -62 Exp[2 Pi I 4/15] + -35 Exp[2 Pi I 5/15] + -44 Exp[2 Pi I 6/15] + -64 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (84 + -14 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 60 Exp[2 Pi I 3/15] + -30 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 6/15] + -84 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + -24 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -22 Exp[2 Pi I 4/15] + -25 Exp[2 Pi I 5/15] + -13 Exp[2 Pi I 6/15] + -17 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (48 + -4 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 33 Exp[2 Pi I 3/15] + -48 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + -68 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-16 + -26 Exp[2 Pi I/15] + -25 Exp[2 Pi I 3/15] + -7 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -5 Exp[2 Pi I 6/15] + 7 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-83 + 11 Exp[2 Pi I/15] + 17 Exp[2 Pi I 2/15] + -65 Exp[2 Pi I 3/15] + 34 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 71 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + 40 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (38 + 16 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 41 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + -23 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (67 + -41 Exp[2 Pi I/15] + -29 Exp[2 Pi I 2/15] + 47 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + -87 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (74 + -6 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + 60 Exp[2 Pi I 3/15] + -17 Exp[2 Pi I 4/15] + 34 Exp[2 Pi I 5/15] + 25 Exp[2 Pi I 6/15] + -78 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (53 + -20 Exp[2 Pi I/15] + -44 Exp[2 Pi I 2/15] + 26 Exp[2 Pi I 3/15] + -37 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 6/15] + -65 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + -8 Exp[2 Pi I/15] + -20 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + -22 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-74 + 20 Exp[2 Pi I/15] + 38 Exp[2 Pi I 2/15] + -44 Exp[2 Pi I 3/15] + 43 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + -7 Exp[2 Pi I 6/15] + 92 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-43 + 14 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 33 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 53 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (131 + -14 Exp[2 Pi I/15] + -45 Exp[2 Pi I 2/15] + 80 Exp[2 Pi I 3/15] + -58 Exp[2 Pi I 4/15] + 71 Exp[2 Pi I 5/15] + 60 Exp[2 Pi I 6/15] + -107 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (14 + 13 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 15 Exp[2 Pi I 4/15] + 34 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (92 + -58 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + 52 Exp[2 Pi I 3/15] + -74 Exp[2 Pi I 4/15] + 40 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -116 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (55 + 38 Exp[2 Pi I/15] + 27 Exp[2 Pi I 2/15] + 54 Exp[2 Pi I 3/15] + 30 Exp[2 Pi I 4/15] + 59 Exp[2 Pi I 5/15] + 52 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (38 + -9 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + -33 Exp[2 Pi I 4/15] + 36 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -23 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-91 + -27 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + -73 Exp[2 Pi I 3/15] + 34 Exp[2 Pi I 4/15] + -25 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 58 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (22 + -1 Exp[2 Pi I/15] + 5 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -25 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -15 Exp[2 Pi I 6/15] + -27 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (16 + -18 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 14 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + -11 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + -13 Exp[2 Pi I 5/15] + 9 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (12 + 3 Exp[2 Pi I/15] + 21 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + 29 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 5 Exp[2 Pi I 6/15] + 19 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (54 + -12 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -43 Exp[2 Pi I 4/15] + 27 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + -60 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-69 + 40 Exp[2 Pi I/15] + 45 Exp[2 Pi I 2/15] + -35 Exp[2 Pi I 3/15] + 64 Exp[2 Pi I 4/15] + -29 Exp[2 Pi I 5/15] + 82 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -66 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + -40 Exp[2 Pi I 6/15] + -68 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-24 + 20 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 29 Exp[2 Pi I 4/15] + -19 Exp[2 Pi I 5/15] + -9 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (111 + 18 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 93 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 67 Exp[2 Pi I 5/15] + 70 Exp[2 Pi I 6/15] + -76 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (65 + -55 Exp[2 Pi I/15] + -41 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + -91 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -34 Exp[2 Pi I 6/15] + -114 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (22 + -27 Exp[2 Pi I/15] + -25 Exp[2 Pi I 2/15] + 15 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 17 Exp[2 Pi I 5/15] + -23 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (48 + 16 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 42 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 62 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-37 + -27 Exp[2 Pi I/15] + -5 Exp[2 Pi I 2/15] + -42 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (82 + -15 Exp[2 Pi I/15] + -17 Exp[2 Pi I 2/15] + 57 Exp[2 Pi I 3/15] + -46 Exp[2 Pi I 4/15] + 31 Exp[2 Pi I 5/15] + 40 Exp[2 Pi I 6/15] + -75 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-8 + -31 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + -21 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + -31 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (5 + 13 Exp[2 Pi I/15] + 25 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-16 + 18 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -14 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (76 + -7 Exp[2 Pi I/15] + -34 Exp[2 Pi I 2/15] + 41 Exp[2 Pi I 3/15] + -31 Exp[2 Pi I 4/15] + 40 Exp[2 Pi I 5/15] + 39 Exp[2 Pi I 6/15] + -66 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-105 + 19 Exp[2 Pi I/15] + 59 Exp[2 Pi I 2/15] + -44 Exp[2 Pi I 3/15] + 80 Exp[2 Pi I 4/15] + -28 Exp[2 Pi I 5/15] + -20 Exp[2 Pi I 6/15] + 112 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 225,
            "c" -> "G",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> -3, "i" -> 1, "k" -> 3|>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 1, "k" -> 4|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (3 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 + -2 Exp[2 Pi I/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-4 + -2 Exp[2 Pi I/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 2, "k" -> 1|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> 3, "i" -> 2, "k" -> 3|>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 2, "k" -> 4|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (2 + 2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-4 + -4 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-6 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (4 + -2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|"e" -> (-2 + -2 Exp[2 Pi I/5]), "i" -> 4, "k" -> 3|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-4 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (-4 + -4 Exp[2 Pi I 2/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (-2 + -2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-4 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 3, "k" -> 1|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> 3, "i" -> 3, "k" -> 3|>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 3, "k" -> 4|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 3, "k" -> 5|>,
                  <|
                    "e" -> (-1 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 3/5]), "i" -> 4, "k" -> 3|>,
                  <|
                    "e" -> (3 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-2 + -2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (4 + 4 Exp[2 Pi I/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (2 + 2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-2 + -2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (2 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/5] + 2 Exp[2 Pi I 2/5] + 2 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 6/15] + Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (2 + 2 Exp[2 Pi I 2/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (1 + Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (2 + -1 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> -3 Exp[2 Pi I/3], "i" -> 4, "k" -> 1|>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/3]), "i" -> 4, "k" -> 2|>,
                  <|"e" -> -3, "i" -> 4, "k" -> 3|>,
                  <|"e" -> 3 Exp[2 Pi I/3], "i" -> 4, "k" -> 4|>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/3]), "i" -> 4, "k" -> 5|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (146880 + -23328 Exp[2 Pi I 2/5] + -23328 Exp[2 Pi I 3/5]),
            "c" -> "H",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (38 + -15 Exp[2 Pi I/5] + -18 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-24 + 4 Exp[2 Pi I/15] + 52 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (80 + 30 Exp[2 Pi I/5] + 24 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-12 + 2 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-162 + 156 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -146 Exp[2 Pi I 3/15] + 84 Exp[2 Pi I 4/15] + -72 Exp[2 Pi I 5/15] + -62 Exp[2 Pi I 6/15] + 80 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (52 + 13 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + 9 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (82 + -56 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 56 Exp[2 Pi I 3/15] + -112 Exp[2 Pi I 4/15] + 52 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (52 + -26 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -30 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (41 + -28 Exp[2 Pi I/15] + -13 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -43 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-86 + -78 Exp[2 Pi I/15] + 48 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -126 Exp[2 Pi I 6/15] + 138 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (39 + -13 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -16 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + -52 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (78 + 26 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + 20 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + -26 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (130 + -84 Exp[2 Pi I/15] + -124 Exp[2 Pi I 2/15] + 78 Exp[2 Pi I 3/15] + -168 Exp[2 Pi I 4/15] + 78 Exp[2 Pi I 5/15] + 126 Exp[2 Pi I 6/15] + -214 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (53 + 15 Exp[2 Pi I/5] + 11 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-52 + 104 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (50 + -30 Exp[2 Pi I/5] + -34 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-26 + 52 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 28 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + 6 Exp[2 Pi I/15] + 84 Exp[2 Pi I 2/15] + 60 Exp[2 Pi I 3/15] + 78 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 62 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (24 + -4 Exp[2 Pi I/15] + -52 Exp[2 Pi I 2/15] + 26 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (-42 + -45 Exp[2 Pi I/5] + -42 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 2|>,
                  <|
                    "e" -> (24 + -4 Exp[2 Pi I/15] + -52 Exp[2 Pi I 2/15] + 26 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-162 + 156 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 84 Exp[2 Pi I 4/15] + -72 Exp[2 Pi I 5/15] + 78 Exp[2 Pi I 6/15] + 90 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-12 + 2 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-82 + 56 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 112 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (39 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 39 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-82 + 56 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 112 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-96 + -78 Exp[2 Pi I/15] + -72 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (41 + -28 Exp[2 Pi I/15] + -13 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 26 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -43 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (6 + 52 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (-39 + -39 Exp[2 Pi I/5] + -36 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (6 + 52 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-84 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 78 Exp[2 Pi I 3/15] + -168 Exp[2 Pi I 4/15] + 78 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + -84 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + -26 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (52 + -104 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + 45 Exp[2 Pi I/5] + 45 Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (52 + -104 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-162 + 6 Exp[2 Pi I/15] + 84 Exp[2 Pi I 2/15] + -90 Exp[2 Pi I 3/15] + 78 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -78 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-26 + 52 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 28 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (80 + 30 Exp[2 Pi I/5] + 24 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-24 + 4 Exp[2 Pi I/15] + 52 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (8 + 120 Exp[2 Pi I/5] + 120 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (24 + -4 Exp[2 Pi I/15] + -52 Exp[2 Pi I 2/15] + 26 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (80 + 30 Exp[2 Pi I/5] + 24 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (52 + -26 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -30 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (82 + -56 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 56 Exp[2 Pi I 3/15] + -112 Exp[2 Pi I 4/15] + 52 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|"e" -> (-104 + -104 Exp[2 Pi I/5] + -96 Exp[2 Pi I 3/5]), "i" -> 2, "k" -> 3|>,
                  <|
                    "e" -> (-82 + 56 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 112 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (52 + -26 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -30 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (78 + 26 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + 20 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + -52 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (104 Exp[2 Pi I/5] + 8 Exp[2 Pi I 2/5] + 104 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + 52 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (78 + 26 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + 20 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (50 + -30 Exp[2 Pi I/5] + -34 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-52 + 104 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|"e" -> (-112 + -120 Exp[2 Pi I/5] + -112 Exp[2 Pi I 2/5]), "i" -> 4, "k" -> 3|>,
                  <|
                    "e" -> (52 + -104 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (50 + -30 Exp[2 Pi I/5] + -34 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (12 + -2 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 13 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + -156 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 78 Exp[2 Pi I 3/15] + -84 Exp[2 Pi I 4/15] + 72 Exp[2 Pi I 5/15] + 6 Exp[2 Pi I 6/15] + -72 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-24 + 4 Exp[2 Pi I/15] + 52 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (-42 + -45 Exp[2 Pi I/5] + -42 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-24 + 4 Exp[2 Pi I/15] + 52 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 52 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-41 + 28 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 43 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-78 + 78 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 78 Exp[2 Pi I 6/15] + -78 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (82 + -56 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 56 Exp[2 Pi I 3/15] + -112 Exp[2 Pi I 4/15] + 52 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (39 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 39 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (82 + -56 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 56 Exp[2 Pi I 3/15] + -112 Exp[2 Pi I 4/15] + 52 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + 26 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-246 + 84 Exp[2 Pi I/15] + 84 Exp[2 Pi I 2/15] + -90 Exp[2 Pi I 3/15] + 168 Exp[2 Pi I 4/15] + -78 Exp[2 Pi I 5/15] + -78 Exp[2 Pi I 6/15] + 174 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + -52 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|"e" -> (-39 + -39 Exp[2 Pi I/5] + -36 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 4|>,
                  <|
                    "e" -> (-6 + -52 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (26 + -52 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -28 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -27 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-90 + -6 Exp[2 Pi I/15] + -72 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + -78 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + -6 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-52 + 104 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + 45 Exp[2 Pi I/5] + 45 Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-52 + 104 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|
                    "e" -> (-6 + -156 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -62 Exp[2 Pi I 3/15] + -84 Exp[2 Pi I 4/15] + 72 Exp[2 Pi I 5/15] + -134 Exp[2 Pi I 6/15] + -82 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (12 + -2 Exp[2 Pi I/15] + -26 Exp[2 Pi I 2/15] + 13 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (80 + 30 Exp[2 Pi I/5] + 24 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (24 + -4 Exp[2 Pi I/15] + -52 Exp[2 Pi I 2/15] + 26 Exp[2 Pi I 3/15] + -52 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 24 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (38 + -15 Exp[2 Pi I/5] + -18 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-68 + 78 Exp[2 Pi I/15] + 132 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + -42 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-41 + 28 Exp[2 Pi I/15] + 13 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 56 Exp[2 Pi I 4/15] + -26 Exp[2 Pi I 5/15] + -14 Exp[2 Pi I 6/15] + 43 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (52 + -26 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -30 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-82 + 56 Exp[2 Pi I/15] + 26 Exp[2 Pi I 2/15] + -56 Exp[2 Pi I 3/15] + 112 Exp[2 Pi I 4/15] + -52 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 86 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (52 + 13 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + 9 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-116 + 84 Exp[2 Pi I/15] + -46 Exp[2 Pi I 2/15] + -90 Exp[2 Pi I 3/15] + 168 Exp[2 Pi I 4/15] + -78 Exp[2 Pi I 5/15] + 42 Exp[2 Pi I 6/15] + 44 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + 26 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 14 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (78 + 26 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + 20 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + 52 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (39 + -13 Exp[2 Pi I/5] + -4 Exp[2 Pi I 2/5] + -16 Exp[2 Pi I 3/5]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (50 + -6 Exp[2 Pi I/15] + -72 Exp[2 Pi I 2/15] + 138 Exp[2 Pi I 3/15] + -78 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + 134 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (26 + -52 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -28 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -27 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (50 + -30 Exp[2 Pi I/5] + -34 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (52 + -104 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -56 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -24 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (53 + 15 Exp[2 Pi I/5] + 11 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "crossing-symmetric"
          |>,
          <|
            "N" -> (5184 + 3168 Exp[2 Pi I 2/5] + 3168 Exp[2 Pi I 3/5]),
            "c" -> "H",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (6 + -3 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (6 + -12 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (12 + -6 Exp[2 Pi I/5] + 12 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (-6 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -20 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (24 + -22 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -14 Exp[2 Pi I 4/15] + 28 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + 6 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-9 + -4 Exp[2 Pi I/15] + 17 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 11 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/5] + 6 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-16 + 8 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (6 + 6 Exp[2 Pi I/5] + 12 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-1 + -10 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-9 + -3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -9 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-10 + -2 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-18 + -6 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -18 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (14 + -8 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-6 + 12 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|"e" -> (6 + -3 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 2|>,
                  <|
                    "e" -> (-12 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -11 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 20 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-18 + 22 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 14 Exp[2 Pi I 4/15] + -28 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + 3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + -8 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 4 Exp[2 Pi I/15] + -17 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -11 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (22 + -8 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (3 + 3 Exp[2 Pi I/5] + 6 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 2|>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 16 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + 10 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-2 + 2 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-9 + -3 Exp[2 Pi I/5] + -3 Exp[2 Pi I 2/5] + -9 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (4 + -16 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-14 + 8 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (12 + -6 Exp[2 Pi I/5] + 12 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 1|>,
                  <|
                    "e" -> (12 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|"e" -> (-12 + 6 Exp[2 Pi I/5] + -12 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (6 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + 6 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (6 + 8 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + 8 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|"e" -> (6 + 6 Exp[2 Pi I/5] + 12 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 1|>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -16 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -16 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|"e" -> (-6 + -6 Exp[2 Pi I/5] + -12 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 5|>,
                  <|
                    "e" -> (-18 + -6 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5] + -18 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-4 + 16 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + 16 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + 6 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5] + 18 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (6 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 13 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-12 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (-6 + 3 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-6 + 12 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-3 + 4 Exp[2 Pi I/15] + 7 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + -8 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-24 + 22 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 14 Exp[2 Pi I 4/15] + -28 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-11 + 10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 16 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/5] + -6 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 4|>,
                  <|
                    "e" -> (16 + -8 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (10 + 8 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (4 + -16 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 5/15] + -8 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 3 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 9 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + 2 Exp[2 Pi I/15] + -6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 5,
                "terms" -> {
                  <|
                    "e" -> (-6 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -13 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|"e" -> (-12 + 6 Exp[2 Pi I/5] + -12 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 3|>,
                  <|
                    "e" -> (6 + -12 Exp[2 Pi I/15] + -8 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -4 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|"e" -> (-6 + 3 Exp[2 Pi I/5] + -6 Exp[2 Pi I 2/5]), "i" -> 1, "k" -> 5|>,
                  <|
                    "e" -> (3 + -4 Exp[2 Pi I/15] + -7 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5] + -6 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (18 + -22 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -14 Exp[2 Pi I 4/15] + 28 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + -3 Exp[2 Pi I 3/5]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (11 + -10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -10 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|"e" -> (-6 + -6 Exp[2 Pi I/5] + -12 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 3|>,
                  <|
                    "e" -> (-22 + 8 Exp[2 Pi I/15] + 14 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + 8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|"e" -> (-3 + -3 Exp[2 Pi I/5] + -6 Exp[2 Pi I 3/5]), "i" -> 3, "k" -> 5|>,
                  <|
                    "e" -> (-10 + -8 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 4 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (18 + 6 Exp[2 Pi I/5] + 6 Exp[2 Pi I 2/5] + 18 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (2 + -2 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 3 Exp[2 Pi I/5] + 3 Exp[2 Pi I 2/5] + 9 Exp[2 Pi I 3/5]),
                    "i" -> 4,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "crossing-antisymmetric"
          |>
        }
      |>,
      <|
        "a" -> "H",
        "b" -> "H",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/14/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 360,
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (4 + 2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|
                    "e" -> (-3 + 2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (6 + -8 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> (-4 + -2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-4 + -5 Exp[2 Pi I/3]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (3 + -2 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (4 + 5 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-1 + -5 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|"e" -> (1 + 5 Exp[2 Pi I/3]), "i" -> 4, "k" -> 3|>,
                  <|"e" -> (-2 + 2 Exp[2 Pi I/3]), "i" -> 4, "k" -> 5|>,
                  <|
                    "e" -> (-6 + 8 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + -2 Exp[2 Pi I/3]), "i" -> 5, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-3 + 2 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + -6 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|
                    "e" -> (-3 + 6 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + -2 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (3 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (2 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (5 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + 6 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-6 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|
                    "e" -> (6 + -6 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-4 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 360,
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (4 + 2 Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|
                    "e" -> (3 + -2 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-6 + 8 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|"e" -> (-4 + -2 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-4 + -5 Exp[2 Pi I/3]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-3 + 2 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + -4 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + 4 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|"e" -> (4 + 5 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-1 + -5 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|"e" -> (1 + 5 Exp[2 Pi I/3]), "i" -> 4, "k" -> 3|>,
                  <|"e" -> (-2 + 2 Exp[2 Pi I/3]), "i" -> 4, "k" -> 5|>,
                  <|
                    "e" -> (6 + -8 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + 4 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -4 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + -2 Exp[2 Pi I/3]), "i" -> 5, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (2 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-2 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + 6 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -6 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-6 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (5 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-2 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|
                    "e" -> (6 + -6 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (2 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-4 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (2 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + 2 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + -2 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (4 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (3 + Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 1, "k" -> 4|>,
                  <|
                    "e" -> (-3 + 2 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + -6 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|"e" -> (2 + 4 Exp[2 Pi I/3]), "i" -> 2, "k" -> 5|>,
                  <|
                    "e" -> (-3 + -1 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-1 + 3 Exp[2 Pi I/15] + 3 Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + Exp[2 Pi I 4/15] + Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 4, "k" -> 1|>,
                  <|
                    "e" -> (-3 + 6 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (1 + -3 Exp[2 Pi I/15] + -3 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (1 + 3 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 2 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + -2 Exp[2 Pi I/15] + -1 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -1 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "i" -> 5, "k" -> 2|>,
                  <|
                    "e" -> (3 + -1 Exp[2 Pi I/15] + Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -1 Exp[2 Pi I 4/15] + -1 Exp[2 Pi I 5/15] + Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-1 + -3 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -2 Exp[2 Pi I 5/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> (36720 + -32400 Exp[2 Pi I/15] + 45360 Exp[2 Pi I 2/15] + -29160 Exp[2 Pi I 3/15] + 16200 Exp[2 Pi I 5/15] + -16200 Exp[2 Pi I 6/15] + 12960 Exp[2 Pi I 7/15]),
            "c" -> "G",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (50 + -36 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-5 + 10 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + 36 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-13 + 18 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 9 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-5 + 10 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + 11 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + 16 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (60 + -36 Exp[2 Pi I/15] + 42 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + -18 Exp[2 Pi I/15] + -3 Exp[2 Pi I 3/15] + -9 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -9 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-22 + 36 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (8 + 24 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + 36 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (9 + -18 Exp[2 Pi I/15] + -3 Exp[2 Pi I 3/15] + -9 Exp[2 Pi I 4/15] + 9 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -9 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 22 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 32 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-6 + -36 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + -48 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (5 + -10 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -11 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-13 + 18 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -3 Exp[2 Pi I 4/15] + -9 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + 9 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + -22 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + 36 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 18 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (5 + -10 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -11 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + -16 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-16 + -36 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -36 Exp[2 Pi I 4/15] + 18 Exp[2 Pi I 5/15] + -58 Exp[2 Pi I 6/15] + -18 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (68 + -72 Exp[2 Pi I/15] + 10 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -72 Exp[2 Pi I 4/15] + 96 Exp[2 Pi I 5/15] + -58 Exp[2 Pi I 6/15] + -20 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-9 + -5 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-34 + 42 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-18 + -10 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-7 + 15 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-9 + -5 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (18 + -42 Exp[2 Pi I/15] + 30 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + -48 Exp[2 Pi I 6/15] + -30 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (18 + 10 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (27 + -27 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 36 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + 10 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-34 + 42 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (18 + 10 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-40 + 24 Exp[2 Pi I/15] + 16 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + -72 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -8 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-18 + -10 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-34 + 42 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-18 + -10 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (27 + -27 Exp[2 Pi I/15] + 3 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 36 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-18 + -10 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 6/15] + 32 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-12 Exp[2 Pi I/15] + 18 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (9 + 5 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-7 + 15 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 6/15] + 10 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (18 + 10 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 18 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 6/15] + -32 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-34 + 42 Exp[2 Pi I/15] + -14 Exp[2 Pi I 2/15] + -6 Exp[2 Pi I 3/15] + 12 Exp[2 Pi I 4/15] + -36 Exp[2 Pi I 5/15] + 20 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (9 + 5 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (50 + -42 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 66 Exp[2 Pi I 5/15] + 8 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-66 + 12 Exp[2 Pi I/15] + 44 Exp[2 Pi I 2/15] + -48 Exp[2 Pi I 3/15] + 42 Exp[2 Pi I 4/15] + -66 Exp[2 Pi I 5/15] + -38 Exp[2 Pi I 6/15] + 44 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + -5 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + 18 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + -10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-21 + 27 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -21 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + 11 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + -5 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 5 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (24 + -78 Exp[2 Pi I/15] + 54 Exp[2 Pi I 2/15] + -18 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 54 Exp[2 Pi I 5/15] + -78 Exp[2 Pi I 6/15] + 24 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + 10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-15 + 9 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + 10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-6 + 18 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + 10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (72 + -72 Exp[2 Pi I/15] + 8 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + -48 Exp[2 Pi I 4/15] + 96 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (6 + -10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-6 + 18 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (6 + -10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-15 + 9 Exp[2 Pi I/15] + 6 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + 18 Exp[2 Pi I 4/15] + -27 Exp[2 Pi I 5/15] + 3 Exp[2 Pi I 6/15] + -3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (6 + -10 Exp[2 Pi I/15] + 4 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + -22 Exp[2 Pi I 6/15] + -6 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (78 + -48 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -18 Exp[2 Pi I 4/15] + 54 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 6/15] + -72 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-3 + 5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-21 + 27 Exp[2 Pi I/15] + -10 Exp[2 Pi I 2/15] + -3 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + -21 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + 11 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-6 + 10 Exp[2 Pi I/15] + -4 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + 22 Exp[2 Pi I 6/15] + 6 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-6 + 18 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + -12 Exp[2 Pi I 4/15] + 6 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-3 + 5 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -5 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + 3 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-12 + 42 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 6 Exp[2 Pi I 3/15] + 42 Exp[2 Pi I 4/15] + -66 Exp[2 Pi I 5/15] + 58 Exp[2 Pi I 6/15] + -52 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 5
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (-12 + 36 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 40 Exp[2 Pi I 3/15] + 36 Exp[2 Pi I 4/15] + -18 Exp[2 Pi I 5/15] + 58 Exp[2 Pi I 6/15] + -36 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (11 + 5 Exp[2 Pi I 2/15] + -7 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + 11 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-18 + 24 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (22 + 10 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-15 + 24 Exp[2 Pi I/15] + -9 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (11 + 5 Exp[2 Pi I 2/15] + -7 Exp[2 Pi I 3/15] + 5 Exp[2 Pi I 4/15] + 11 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (18 + -24 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 18 Exp[2 Pi I 6/15] + -66 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-22 + -10 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (3 + 9 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 9 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-22 + -10 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-18 + 24 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-22 + -10 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (24 + -48 Exp[2 Pi I/15] + -8 Exp[2 Pi I 3/15] + -24 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -32 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (22 + 10 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-18 + 24 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (22 + 10 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (3 + 9 Exp[2 Pi I 2/15] + 3 Exp[2 Pi I 3/15] + 9 Exp[2 Pi I 4/15] + 3 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (22 + 10 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + 22 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (48 + -84 Exp[2 Pi I/15] + 72 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + -24 Exp[2 Pi I 4/15] + 42 Exp[2 Pi I 5/15] + -78 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-11 + -5 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + -11 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-15 + 24 Exp[2 Pi I/15] + -9 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + 3 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-22 + -10 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + -22 Exp[2 Pi I 6/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-18 + 24 Exp[2 Pi I/15] + -18 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -6 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-11 + -5 Exp[2 Pi I 2/15] + 7 Exp[2 Pi I 3/15] + -5 Exp[2 Pi I 4/15] + -11 Exp[2 Pi I 6/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (18 + -24 Exp[2 Pi I/15] + 72 Exp[2 Pi I 2/15] + -26 Exp[2 Pi I 3/15] + 6 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + -38 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 5
                  |>
                }
              |>
            },
            "separation" -> "exchange-symmetric"
          |>,
          <|
            "N" -> (24600 + 48000 Exp[2 Pi I/15] + 4800 Exp[2 Pi I 2/15] + -28800 Exp[2 Pi I 3/15] + -24000 Exp[2 Pi I 5/15] + 24000 Exp[2 Pi I 6/15] + 52800 Exp[2 Pi I 7/15]),
            "c" -> "G",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|
                    "e" -> (48 + 24 Exp[2 Pi I/15] + -28 Exp[2 Pi I 2/15] + -9 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + 51 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (20 + -40 Exp[2 Pi I/15] + -48 Exp[2 Pi I 2/15] + 46 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -68 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (12 + -10 Exp[2 Pi I 2/15] + 36 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 23 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + -34 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-48 + -24 Exp[2 Pi I/15] + 28 Exp[2 Pi I 2/15] + 9 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + -51 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (4 + 48 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 24 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 23 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 13 Exp[2 Pi I 6/15] + -34 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-58 + 30 Exp[2 Pi I 2/15] + -34 Exp[2 Pi I 3/15] + 30 Exp[2 Pi I 4/15] + -58 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-20 + 40 Exp[2 Pi I/15] + 48 Exp[2 Pi I 2/15] + -46 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 68 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-4 + -48 Exp[2 Pi I/15] + 16 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-4 + -48 Exp[2 Pi I/15] + 16 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 24 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -24 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (20 + -40 Exp[2 Pi I/15] + -48 Exp[2 Pi I 2/15] + 46 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 26 Exp[2 Pi I 6/15] + -68 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-12 + 10 Exp[2 Pi I 2/15] + -36 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -13 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (4 + 48 Exp[2 Pi I/15] + -16 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -24 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 24 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (44 + -24 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 5 Exp[2 Pi I 3/15] + -24 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -12 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -23 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -13 Exp[2 Pi I 6/15] + 34 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (58 + -30 Exp[2 Pi I 2/15] + 34 Exp[2 Pi I 3/15] + -30 Exp[2 Pi I 4/15] + 58 Exp[2 Pi I 6/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-20 + 40 Exp[2 Pi I/15] + 48 Exp[2 Pi I 2/15] + -46 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -26 Exp[2 Pi I 6/15] + 68 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-44 + 24 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -5 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 12 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|
                    "e" -> (-48 + 48 Exp[2 Pi I/15] + 21 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + 48 Exp[2 Pi I 4/15] + -44 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 61 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-24 + 20 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (96 + -30 Exp[2 Pi I/15] + -66 Exp[2 Pi I 2/15] + 30 Exp[2 Pi I 3/15] + -60 Exp[2 Pi I 4/15] + 70 Exp[2 Pi I 5/15] + 58 Exp[2 Pi I 6/15] + -56 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-12 + 10 Exp[2 Pi I/15] + 23 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + -13 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (48 + -48 Exp[2 Pi I/15] + -21 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + -48 Exp[2 Pi I 4/15] + 44 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -61 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-12 + 56 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 38 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-12 + 10 Exp[2 Pi I/15] + 23 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + -13 Exp[2 Pi I 6/15] + 13 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-54 + 10 Exp[2 Pi I/15] + 44 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -50 Exp[2 Pi I 5/15] + -12 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (24 + -20 Exp[2 Pi I/15] + -46 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (12 + -56 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -38 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (12 + -56 Exp[2 Pi I/15] + 2 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 48 Exp[2 Pi I 5/15] + -10 Exp[2 Pi I 6/15] + -38 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-24 + 20 Exp[2 Pi I/15] + 46 Exp[2 Pi I 2/15] + -24 Exp[2 Pi I 3/15] + -26 Exp[2 Pi I 6/15] + 26 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-96 + 30 Exp[2 Pi I/15] + 66 Exp[2 Pi I 2/15] + -30 Exp[2 Pi I 3/15] + 60 Exp[2 Pi I 4/15] + -70 Exp[2 Pi I 5/15] + -58 Exp[2 Pi I 6/15] + 56 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (12 + -10 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-12 + 56 Exp[2 Pi I/15] + -2 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -48 Exp[2 Pi I 5/15] + 10 Exp[2 Pi I 6/15] + 38 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-36 + -8 Exp[2 Pi I/15] + 23 Exp[2 Pi I 2/15] + -16 Exp[2 Pi I 3/15] + 32 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -51 Exp[2 Pi I 6/15] + 23 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (12 + -10 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + 13 Exp[2 Pi I 6/15] + -13 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (54 + -10 Exp[2 Pi I/15] + -44 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 50 Exp[2 Pi I 5/15] + 12 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (24 + -20 Exp[2 Pi I/15] + -46 Exp[2 Pi I 2/15] + 24 Exp[2 Pi I 3/15] + 26 Exp[2 Pi I 6/15] + -26 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (36 + 8 Exp[2 Pi I/15] + -23 Exp[2 Pi I 2/15] + 16 Exp[2 Pi I 3/15] + -32 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 51 Exp[2 Pi I 6/15] + -23 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|
                    "e" -> (-3 + 32 Exp[2 Pi I/15] + 27 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 27 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-42 + 20 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-48 + 50 Exp[2 Pi I/15] + 12 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -80 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-21 + 10 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -23 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (3 + -32 Exp[2 Pi I/15] + -27 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + -27 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (42 + 24 Exp[2 Pi I/15] + -38 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-21 + 10 Exp[2 Pi I/15] + 11 Exp[2 Pi I 2/15] + -10 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -23 Exp[2 Pi I 6/15] + 21 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (72 + -70 Exp[2 Pi I/15] + -58 Exp[2 Pi I 2/15] + 32 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + 80 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -68 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (42 + -20 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-42 + -24 Exp[2 Pi I/15] + 38 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-42 + -24 Exp[2 Pi I/15] + 38 Exp[2 Pi I 2/15] + -8 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -8 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -2 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (-42 + 20 Exp[2 Pi I/15] + 22 Exp[2 Pi I 2/15] + -20 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -20 Exp[2 Pi I 5/15] + -46 Exp[2 Pi I 6/15] + 42 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (48 + -50 Exp[2 Pi I/15] + -12 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + 80 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (21 + -10 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 23 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (42 + 24 Exp[2 Pi I/15] + -38 Exp[2 Pi I 2/15] + 8 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 8 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 2 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-45 + 8 Exp[2 Pi I/15] + 65 Exp[2 Pi I 2/15] + -28 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + -4 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 25 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (21 + -10 Exp[2 Pi I/15] + -11 Exp[2 Pi I 2/15] + 10 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 23 Exp[2 Pi I 6/15] + -21 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-72 + 70 Exp[2 Pi I/15] + 58 Exp[2 Pi I 2/15] + -32 Exp[2 Pi I 3/15] + 40 Exp[2 Pi I 4/15] + -80 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 68 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (42 + -20 Exp[2 Pi I/15] + -22 Exp[2 Pi I 2/15] + 20 Exp[2 Pi I 3/15] + -40 Exp[2 Pi I 4/15] + 20 Exp[2 Pi I 5/15] + 46 Exp[2 Pi I 6/15] + -42 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (45 + -8 Exp[2 Pi I/15] + -65 Exp[2 Pi I 2/15] + 28 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + 4 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -25 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|
                    "e" -> (33 + -24 Exp[2 Pi I/15] + -60 Exp[2 Pi I 2/15] + 53 Exp[2 Pi I 3/15] + -24 Exp[2 Pi I 4/15] + 12 Exp[2 Pi I 5/15] + 41 Exp[2 Pi I 6/15] + -60 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (46 + -20 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-30 + 60 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -58 Exp[2 Pi I 3/15] + 30 Exp[2 Pi I 4/15] + -30 Exp[2 Pi I 5/15] + -28 Exp[2 Pi I 6/15] + 54 Exp[2 Pi I 7/15]),
                    "i" -> 1,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (23 + -10 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 6/15]),
                    "i" -> 1,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-33 + 24 Exp[2 Pi I/15] + 60 Exp[2 Pi I 2/15] + -53 Exp[2 Pi I 3/15] + 24 Exp[2 Pi I 4/15] + -12 Exp[2 Pi I 5/15] + -41 Exp[2 Pi I 6/15] + 60 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (26 + 32 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + -16 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (23 + -10 Exp[2 Pi I 2/15] + -1 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 23 Exp[2 Pi I 6/15]),
                    "i" -> 2,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (10 + -20 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + 12 Exp[2 Pi I 3/15] + -10 Exp[2 Pi I 4/15] + 10 Exp[2 Pi I 5/15] + 2 Exp[2 Pi I 6/15] + 14 Exp[2 Pi I 7/15]),
                    "i" -> 2,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-46 + 20 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -46 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-26 + -32 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + 16 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-26 + -32 Exp[2 Pi I/15] + 24 Exp[2 Pi I 2/15] + -14 Exp[2 Pi I 3/15] + 8 Exp[2 Pi I 4/15] + 16 Exp[2 Pi I 5/15] + -30 Exp[2 Pi I 6/15] + -16 Exp[2 Pi I 7/15]),
                    "i" -> 3,
                    "k" -> 4
                  |>,
                  <|
                    "e" -> (46 + -20 Exp[2 Pi I 2/15] + -2 Exp[2 Pi I 3/15] + -20 Exp[2 Pi I 4/15] + 46 Exp[2 Pi I 6/15]),
                    "i" -> 3,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (30 + -60 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 58 Exp[2 Pi I 3/15] + -30 Exp[2 Pi I 4/15] + 30 Exp[2 Pi I 5/15] + 28 Exp[2 Pi I 6/15] + -54 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-23 + 10 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -23 Exp[2 Pi I 6/15]),
                    "i" -> 4,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (26 + 32 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + 14 Exp[2 Pi I 3/15] + -8 Exp[2 Pi I 4/15] + -16 Exp[2 Pi I 5/15] + 30 Exp[2 Pi I 6/15] + 16 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (7 + -56 Exp[2 Pi I/15] + -36 Exp[2 Pi I 2/15] + 39 Exp[2 Pi I 3/15] + -16 Exp[2 Pi I 4/15] + 28 Exp[2 Pi I 5/15] + 11 Exp[2 Pi I 6/15] + -76 Exp[2 Pi I 7/15]),
                    "i" -> 4,
                    "k" -> 5
                  |>,
                  <|
                    "e" -> (-23 + 10 Exp[2 Pi I 2/15] + Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -23 Exp[2 Pi I 6/15]),
                    "i" -> 5,
                    "k" -> 1
                  |>,
                  <|
                    "e" -> (-10 + 20 Exp[2 Pi I/15] + -24 Exp[2 Pi I 2/15] + -12 Exp[2 Pi I 3/15] + 10 Exp[2 Pi I 4/15] + -10 Exp[2 Pi I 5/15] + -2 Exp[2 Pi I 6/15] + -14 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 2
                  |>,
                  <|
                    "e" -> (-46 + 20 Exp[2 Pi I 2/15] + 2 Exp[2 Pi I 3/15] + 20 Exp[2 Pi I 4/15] + -46 Exp[2 Pi I 6/15]),
                    "i" -> 5,
                    "k" -> 3
                  |>,
                  <|
                    "e" -> (-7 + 56 Exp[2 Pi I/15] + 36 Exp[2 Pi I 2/15] + -39 Exp[2 Pi I 3/15] + 16 Exp[2 Pi I 4/15] + -28 Exp[2 Pi I 5/15] + -11 Exp[2 Pi I 6/15] + 76 Exp[2 Pi I 7/15]),
                    "i" -> 5,
                    "k" -> 4
                  |>
                }
              |>
            },
            "separation" -> "exchange-antisymmetric"
          |>,
          <|
            "c" -> "H",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/14/couplings/5",
            "separation" -> "so3-parent-lowest"
          |>,
          <|
            "c" -> "H",
            "kappa" -> 2,
            "phase" -> "1",
            "pointer" -> "rotation/I#/clebsch_gordan/products/14/couplings/6",
            "separation" -> "so3-parent-complement"
          |>
        }
      |>
    }
  |>,
  "corepresentation_table" -> <|
    "characters" -> {
      {1, 1, 1, 1, 1},
      {
        3,
        (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
        (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
        0,
        -1
      },
      {
        3,
        (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
        (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
        0,
        -1
      },
      {4, -1, -1, 1, 0},
      {5, 0, 0, -1, 1}
    },
    "classes" -> {{"E"}, {"C5"}, {"C52"}, {"C3"}, {"C2"}},
    "rows" -> {{"A1"}, {"T1"}, {"T2"}, {"G"}, {"H"}}
  |>,
  "corepresentations" -> {
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "A1"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "T1"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "T2"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{0, 0, 0, 1}, {0, 0, 1, 0}, {0, 1, 0, 0}, {1, 0, 0, 0}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "G"
    |>,
    <|
      "N" -> <|
        "N" -> 1,
        "matrix" -> {{0, 0, 0, 0, 1}, {0, 0, 0, 1, 0}, {0, 0, 1, 0, 0}, {0, 1, 0, 0, 0}, {1, 0, 0, 0, 0}}
      |>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "H"
    |>
  },
  "frame" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "node" -> "n20"|>,
  "fusion" -> <|
    "corepresentations" -> {"A1", "T1", "T2", "G", "H"},
    "products" -> {
      <|
        "a" -> "A1",
        "b" -> "A1",
        "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "T1",
        "terms" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "T2",
        "terms" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "G",
        "terms" -> {<|"corepresentation" -> "G", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "H",
        "terms" -> {<|"corepresentation" -> "H", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "T1",
        "b" -> "T1",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T2",
        "terms" -> {
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "G",
        "terms" -> {
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "H",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "T2",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "G",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "H",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "G",
        "b" -> "G",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "G",
        "b" -> "H",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 1|>,
          <|"corepresentation" -> "H", "multiplicity" -> 2|>
        }
      |>,
      <|
        "a" -> "H",
        "b" -> "H",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "G", "multiplicity" -> 2|>,
          <|"corepresentation" -> "H", "multiplicity" -> 2|>
        }
      |>
    }
  |>,
  "group" -> <|
    "G" -> "rotation/Ih#",
    "H" -> "rotation/I#",
    "abstract_type" -> "rotation/Ih#/group/abstract_type",
    "allowed_properties" -> {
      <|
        "irrep" -> "A1u",
        "jahn" -> "aeV2",
        "properties" -> {"the linear magnetoelectric effect"},
        "spaces" -> {"polar-1", "axial-2"}
      |>,
      <|
        "irrep" -> "A1u",
        "jahn" -> "aV3",
        "properties" -> {"the imaginary part of the second-order susceptibility"},
        "spaces" -> {"polar-1", "axial-2", "piezoelectric"}
      |>,
      <|
        "irrep" -> "A1u",
        "jahn" -> "aV{V2}",
        "properties" -> {"the imaginary part of optical rectification"},
        "spaces" -> {"polar-1", "axial-2"}
      |>
    },
    "antiunitary_character" -> "A1u",
    "centralizer" -> <|"normalizer_index" -> 60, "symbol" -> "C_i1'"|>,
    "gap_smallgroup_id" -> "rotation/Ih#/group/gap_smallgroup_id",
    "hermann_mauguin" -> "-5'-3'm'",
    "images" -> <|
      "axial_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/I#"|>,
      "axial_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Ih#"|>,
      "polar_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Ih#"|>,
      "polar_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/I#"|>
    |>,
    "magnetic_type" -> "III",
    "node" -> "n20",
    "normalizer" -> <|"index" -> 2, "symbol" -> "I_h1'"|>,
    "preimage" -> "magnetic-double/2Ih-I#",
    "symbol" -> "I_h(I)",
    "symmetry_number" -> "rotation/Ih#/group/symmetry_number"
  |>,
  "invariants" -> <|
    "bases" -> "rotation/Ih#/subduction_basis",
    "corepresentations" -> {
      <|
        "case" -> "a",
        "complete" -> True,
        "corepresentation" -> "A1",
        "dim" -> 1,
        "generators" -> {<|"components" -> {<|"e" -> 1, "exponents" -> "1"|>}, "degree" -> 1|>},
        "hilbert_series" -> <|"denominator" -> {1}, "numerator" -> {1}|>
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "conjugator" -> "rotation/I#/subduction_unitary/levels/0/chain/image/conjugator",
        "corepresentation" -> "T1",
        "dim" -> 3,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 2|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 2|>}, "degree" -> 6|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 10|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 4|>}, "degree" -> 15|>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/I#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          "numerator" -> "rotation/I#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        |>,
        "ring" -> "rotation/I#/invariants"
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "conjugator" -> "rotation/I#/subduction_unitary/levels/1/chain/image/conjugator",
        "corepresentation" -> "T2",
        "dim" -> 3,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 2|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 2|>}, "degree" -> 6|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 10|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 4|>}, "degree" -> 15|>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/I#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          "numerator" -> "rotation/I#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        |>,
        "ring" -> "rotation/I#/invariants"
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "corepresentation" -> "G",
        "degree_cap" -> 12,
        "dim" -> 4,
        "generators" -> {
          <|
            "components" -> {<|"e" -> 1, "exponents" -> "1,0,0,1"|>, <|"e" -> 1, "exponents" -> "0,1,1,0"|>},
            "degree" -> 2
          |>,
          <|
            "components" -> {
              <|"e" -> 1, "exponents" -> "2,0,1,0"|>,
              <|"e" -> 1, "exponents" -> "1,2,0,0"|>,
              <|"e" -> 1, "exponents" -> "0,1,0,2"|>,
              <|"e" -> 1, "exponents" -> "0,0,2,1"|>
            },
            "degree" -> 3
          |>,
          <|
            "components" -> {
              <|"e" -> 2, "exponents" -> "3,1,0,0"|>,
              <|"e" -> -1, "exponents" -> "2,0,0,2"|>,
              <|"e" -> 4, "exponents" -> "1,1,1,1"|>,
              <|"e" -> 2, "exponents" -> "1,0,3,0"|>,
              <|"e" -> 2, "exponents" -> "0,3,0,1"|>,
              <|"e" -> -1, "exponents" -> "0,2,2,0"|>,
              <|"e" -> 2, "exponents" -> "0,0,1,3"|>
            },
            "degree" -> 4
          |>,
          <|
            "components" -> {
              <|"e" -> 1, "exponents" -> "5,0,0,0"|>,
              <|"e" -> -4, "exponents" -> "3,0,1,1"|>,
              <|"e" -> 6, "exponents" -> "2,2,0,1"|>,
              <|"e" -> 6, "exponents" -> "2,1,2,0"|>,
              <|"e" -> -4, "exponents" -> "1,3,1,0"|>,
              <|"e" -> -4, "exponents" -> "1,1,0,3"|>,
              <|"e" -> 6, "exponents" -> "1,0,2,2"|>,
              <|"e" -> 1, "exponents" -> "0,5,0,0"|>,
              <|"e" -> 6, "exponents" -> "0,2,1,2"|>,
              <|"e" -> -4, "exponents" -> "0,1,3,1"|>,
              <|"e" -> 1, "exponents" -> "0,0,5,0"|>,
              <|"e" -> 1, "exponents" -> "0,0,0,5"|>
            },
            "degree" -> 5
          |>,
          <|
            "components" -> {
              <|"e" -> 1, "exponents" -> "10,0,0,0"|>,
              <|"e" -> 5, "exponents" -> "8,0,1,1"|>,
              <|"e" -> -15, "exponents" -> "7,2,0,1"|>,
              <|"e" -> -20, "exponents" -> "7,1,2,0"|>,
              <|"e" -> 35, "exponents" -> "6,3,1,0"|>,
              <|"e" -> -5, "exponents" -> "6,1,0,3"|>,
              <|"e" -> -10, "exponents" -> "6,0,2,2"|>,
              <|"e" -> -11, "exponents" -> "5,5,0,0"|>,
              <|"e" -> 45, "exponents" -> "5,2,1,2"|>,
              <|"e" -> 40, "exponents" -> "5,1,3,1"|>,
              <|"e" -> 11, "exponents" -> "5,0,5,0"|>,
              <|"e" -> -2, "exponents" -> "5,0,0,5"|>,
              <|"e" -> 25, "exponents" -> "4,4,0,2"|>,
              <|"e" -> -75, "exponents" -> "4,3,2,1"|>,
              <|"e" -> -25, "exponents" -> "4,2,4,0"|>,
              <|"e" -> 50, "exponents" -> "4,1,1,4"|>,
              <|"e" -> -25, "exponents" -> "4,0,3,3"|>,
              <|"e" -> -40, "exponents" -> "3,5,1,1"|>,
              <|"e" -> 25, "exponents" -> "3,4,3,0"|>,
              <|"e" -> -25, "exponents" -> "3,3,0,4"|>,
              <|"e" -> -200, "exponents" -> "3,2,2,3"|>,
              <|"e" -> 75, "exponents" -> "3,1,4,2"|>,
              <|"e" -> -35, "exponents" -> "3,0,6,1"|>,
              <|"e" -> -5, "exponents" -> "3,0,1,6"|>,
              <|"e" -> 20, "exponents" -> "2,7,0,1"|>,
              <|"e" -> 10, "exponents" -> "2,6,2,0"|>,
              <|"e" -> 75, "exponents" -> "2,4,1,3"|>,
              <|"e" -> 200, "exponents" -> "2,3,3,2"|>,
              <|"e" -> -45, "exponents" -> "2,2,5,1"|>,
              <|"e" -> -10, "exponents" -> "2,2,0,6"|>,
              <|"e" -> 15, "exponents" -> "2,1,7,0"|>,
              <|"e" -> 45, "exponents" -> "2,1,2,5"|>,
              <|"e" -> 25, "exponents" -> "2,0,4,4"|>,
              <|"e" -> -5, "exponents" -> "1,8,1,0"|>,
              <|"e" -> -35, "exponents" -> "1,6,0,3"|>,
              <|"e" -> -45, "exponents" -> "1,5,2,2"|>,
              <|"e" -> -50, "exponents" -> "1,4,4,1"|>,
              <|"e" -> 5, "exponents" -> "1,3,6,0"|>,
              <|"e" -> 40, "exponents" -> "1,3,1,5"|>,
              <|"e" -> -75, "exponents" -> "1,2,3,4"|>,
              <|"e" -> -40, "exponents" -> "1,1,5,3"|>,
              <|"e" -> 5, "exponents" -> "1,1,0,8"|>,
              <|"e" -> 20, "exponents" -> "1,0,7,2"|>,
              <|"e" -> -15, "exponents" -> "1,0,2,7"|>,
              <|"e" -> -1, "exponents" -> "0,10,0,0"|>,
              <|"e" -> 15, "exponents" -> "0,7,1,2"|>,
              <|"e" -> 5, "exponents" -> "0,6,3,1"|>,
              <|"e" -> 2, "exponents" -> "0,5,5,0"|>,
              <|"e" -> 11, "exponents" -> "0,5,0,5"|>,
              <|"e" -> -25, "exponents" -> "0,4,2,4"|>,
              <|"e" -> 25, "exponents" -> "0,3,4,3"|>,
              <|"e" -> 10, "exponents" -> "0,2,6,2"|>,
              <|"e" -> -20, "exponents" -> "0,2,1,7"|>,
              <|"e" -> -5, "exponents" -> "0,1,8,1"|>,
              <|"e" -> 35, "exponents" -> "0,1,3,6"|>,
              <|"e" -> -1, "exponents" -> "0,0,10,0"|>,
              <|"e" -> -11, "exponents" -> "0,0,5,5"|>,
              <|"e" -> 1, "exponents" -> "0,0,0,10"|>
            },
            "degree" -> 10
          |>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/I#/subduction_unitary/levels/2/symmetric/generating_function/denominator",
          "numerator" -> "rotation/I#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients"
        |>
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "corepresentation" -> "H",
        "degree_cap" -> 12,
        "dim" -> 5,
        "generators" -> {
          <|
            "components" -> {
              <|"e" -> 2, "exponents" -> "1,0,0,0,1"|>,
              <|"e" -> 2, "exponents" -> "0,1,0,1,0"|>,
              <|"e" -> 1, "exponents" -> "0,0,2,0,0"|>
            },
            "degree" -> 2
          |>,
          <|
            "components" -> {
              <|"e" -> 1, "exponents" -> "3,0,0,0,0"|>,
              <|"e" -> 6, "exponents" -> "2,0,1,0,0"|>,
              <|"e" -> -6, "exponents" -> "2,0,0,0,1"|>,
              <|"e" -> -6, "exponents" -> "1,2,0,0,0"|>,
              <|"e" -> 12, "exponents" -> "1,1,0,1,0"|>,
              <|"e" -> -6, "exponents" -> "1,0,1,0,1"|>,
              <|"e" -> 3, "exponents" -> "1,0,0,2,0"|>,
              <|"e" -> -6, "exponents" -> "1,0,0,0,2"|>,
              <|"e" -> -6, "exponents" -> "0,2,1,0,0"|>,
              <|"e" -> 3, "exponents" -> "0,2,0,0,1"|>,
              <|"e" -> -6, "exponents" -> "0,1,1,1,0"|>,
              <|"e" -> 12, "exponents" -> "0,1,0,1,1"|>,
              <|"e" -> 4, "exponents" -> "0,0,3,0,0"|>,
              <|"e" -> -6, "exponents" -> "0,0,1,2,0"|>,
              <|"e" -> 6, "exponents" -> "0,0,1,0,2"|>,
              <|"e" -> -6, "exponents" -> "0,0,0,2,1"|>,
              <|"e" -> 1, "exponents" -> "0,0,0,0,3"|>
            },
            "degree" -> 3
          |>,
          <|
            "components" -> {
              <|"e" -> 3, "exponents" -> "2,0,0,1,0"|>,
              <|"e" -> 6, "exponents" -> "1,1,1,0,0"|>,
              <|"e" -> 1, "exponents" -> "0,3,0,0,0"|>,
              <|"e" -> 3, "exponents" -> "0,1,0,0,2"|>,
              <|"e" -> 6, "exponents" -> "0,0,1,1,1"|>,
              <|"e" -> 1, "exponents" -> "0,0,0,3,0"|>
            },
            "degree" -> 3
          |>,
          <|
            "components" -> {
              <|"e" -> 14, "exponents" -> "3,0,1,0,0"|>,
              <|"e" -> 21, "exponents" -> "2,2,0,0,0"|>,
              <|"e" -> -9, "exponents" -> "2,0,0,0,2"|>,
              <|"e" -> 24, "exponents" -> "1,1,0,1,1"|>,
              <|"e" -> 12, "exponents" -> "1,0,2,0,1"|>,
              <|"e" -> 42, "exponents" -> "1,0,1,2,0"|>,
              <|"e" -> 42, "exponents" -> "0,2,1,0,1"|>,
              <|"e" -> -9, "exponents" -> "0,2,0,2,0"|>,
              <|"e" -> 12, "exponents" -> "0,1,2,1,0"|>,
              <|"e" -> -4, "exponents" -> "0,0,4,0,0"|>,
              <|"e" -> 14, "exponents" -> "0,0,1,0,3"|>,
              <|"e" -> 21, "exponents" -> "0,0,0,2,2"|>
            },
            "degree" -> 4
          |>,
          <|
            "components" -> {
              <|"e" -> 22, "exponents" -> "5,0,0,0,0"|>,
              <|"e" -> -66, "exponents" -> "4,0,1,0,0"|>,
              <|"e" -> -19, "exponents" -> "4,0,0,0,1"|>,
              <|"e" -> 44, "exponents" -> "3,2,0,0,0"|>,
              <|"e" -> 80, "exponents" -> "3,1,0,1,0"|>,
              <|"e" -> -4, "exponents" -> "3,0,2,0,0"|>,
              <|"e" -> -48, "exponents" -> "3,0,1,0,1"|>,
              <|"e" -> 44, "exponents" -> "3,0,0,2,0"|>,
              <|"e" -> 4, "exponents" -> "3,0,0,0,2"|>,
              <|"e" -> -66, "exponents" -> "2,2,1,0,0"|>,
              <|"e" -> -84, "exponents" -> "2,2,0,0,1"|>,
              <|"e" -> -48, "exponents" -> "2,1,1,1,0"|>,
              <|"e" -> -48, "exponents" -> "2,1,0,1,1"|>,
              <|"e" -> 64, "exponents" -> "2,0,3,0,0"|>,
              <|"e" -> 24, "exponents" -> "2,0,2,0,1"|>,
              <|"e" -> 132, "exponents" -> "2,0,1,2,0"|>,
              <|"e" -> -18, "exponents" -> "2,0,1,0,2"|>,
              <|"e" -> 42, "exponents" -> "2,0,0,2,1"|>,
              <|"e" -> 4, "exponents" -> "2,0,0,0,3"|>,
              <|"e" -> 33, "exponents" -> "1,4,0,0,0"|>,
              <|"e" -> 48, "exponents" -> "1,3,0,1,0"|>,
              <|"e" -> 24, "exponents" -> "1,2,2,0,0"|>,
              <|"e" -> 48, "exponents" -> "1,2,1,0,1"|>,
              <|"e" -> 36, "exponents" -> "1,2,0,2,0"|>,
              <|"e" -> 42, "exponents" -> "1,2,0,0,2"|>,
              <|"e" -> -48, "exponents" -> "1,1,2,1,0"|>,
              <|"e" -> -168, "exponents" -> "1,1,1,1,1"|>,
              <|"e" -> -24, "exponents" -> "1,1,0,3,0"|>,
              <|"e" -> -48, "exponents" -> "1,1,0,1,2"|>,
              <|"e" -> 80, "exponents" -> "1,0,3,0,1"|>,
              <|"e" -> -12, "exponents" -> "1,0,2,2,0"|>,
              <|"e" -> 24, "exponents" -> "1,0,2,0,2"|>,
              <|"e" -> 48, "exponents" -> "1,0,1,2,1"|>,
              <|"e" -> -48, "exponents" -> "1,0,1,0,3"|>,
              <|"e" -> -66, "exponents" -> "1,0,0,4,0"|>,
              <|"e" -> -84, "exponents" -> "1,0,0,2,2"|>,
              <|"e" -> -19, "exponents" -> "1,0,0,0,4"|>,
              <|"e" -> -66, "exponents" -> "0,4,1,0,0"|>,
              <|"e" -> -66, "exponents" -> "0,4,0,0,1"|>,
              <|"e" -> 48, "exponents" -> "0,3,1,1,0"|>,
              <|"e" -> -24, "exponents" -> "0,3,0,1,1"|>,
              <|"e" -> -64, "exponents" -> "0,2,3,0,0"|>,
              <|"e" -> -12, "exponents" -> "0,2,2,0,1"|>,
              <|"e" -> -18, "exponents" -> "0,2,1,2,0"|>,
              <|"e" -> 132, "exponents" -> "0,2,1,0,2"|>,
              <|"e" -> 36, "exponents" -> "0,2,0,2,1"|>,
              <|"e" -> 44, "exponents" -> "0,2,0,0,3"|>,
              <|"e" -> 80, "exponents" -> "0,1,3,1,0"|>,
              <|"e" -> -48, "exponents" -> "0,1,2,1,1"|>,
              <|"e" -> 48, "exponents" -> "0,1,1,3,0"|>,
              <|"e" -> -48, "exponents" -> "0,1,1,1,2"|>,
              <|"e" -> 48, "exponents" -> "0,1,0,3,1"|>,
              <|"e" -> 80, "exponents" -> "0,1,0,1,3"|>,
              <|"e" -> -16, "exponents" -> "0,0,5,0,0"|>,
              <|"e" -> -64, "exponents" -> "0,0,3,2,0"|>,
              <|"e" -> 64, "exponents" -> "0,0,3,0,2"|>,
              <|"e" -> 24, "exponents" -> "0,0,2,2,1"|>,
              <|"e" -> -4, "exponents" -> "0,0,2,0,3"|>,
              <|"e" -> -66, "exponents" -> "0,0,1,4,0"|>,
              <|"e" -> -66, "exponents" -> "0,0,1,2,2"|>,
              <|"e" -> -66, "exponents" -> "0,0,1,0,4"|>,
              <|"e" -> 33, "exponents" -> "0,0,0,4,1"|>,
              <|"e" -> 44, "exponents" -> "0,0,0,2,3"|>,
              <|"e" -> 22, "exponents" -> "0,0,0,0,5"|>
            },
            "degree" -> 5
          |>,
          <|
            "components" -> {
              <|"e" -> 11, "exponents" -> "4,1,0,0,0"|>,
              <|"e" -> -16, "exponents" -> "3,0,0,1,1"|>,
              <|"e" -> 12, "exponents" -> "2,1,1,0,1"|>,
              <|"e" -> 6, "exponents" -> "2,1,0,2,0"|>,
              <|"e" -> 36, "exponents" -> "2,0,2,1,0"|>,
              <|"e" -> 24, "exponents" -> "1,3,0,0,1"|>,
              <|"e" -> 12, "exponents" -> "1,2,1,1,0"|>,
              <|"e" -> -16, "exponents" -> "1,1,3,0,0"|>,
              <|"e" -> -16, "exponents" -> "1,1,0,0,3"|>,
              <|"e" -> 12, "exponents" -> "1,0,1,1,2"|>,
              <|"e" -> 24, "exponents" -> "1,0,0,3,1"|>,
              <|"e" -> -9, "exponents" -> "0,4,0,1,0"|>,
              <|"e" -> 12, "exponents" -> "0,3,2,0,0"|>,
              <|"e" -> 6, "exponents" -> "0,2,0,1,2"|>,
              <|"e" -> 36, "exponents" -> "0,1,2,0,2"|>,
              <|"e" -> 12, "exponents" -> "0,1,1,2,1"|>,
              <|"e" -> -9, "exponents" -> "0,1,0,4,0"|>,
              <|"e" -> -16, "exponents" -> "0,0,3,1,1"|>,
              <|"e" -> 12, "exponents" -> "0,0,2,3,0"|>,
              <|"e" -> 11, "exponents" -> "0,0,0,1,4"|>
            },
            "degree" -> 5
          |>,
          <|
            "components" -> {
              <|"e" -> 326, "exponents" -> "6,0,0,0,0"|>,
              <|"e" -> -150, "exponents" -> "5,0,1,0,0"|>,
              <|"e" -> 150, "exponents" -> "5,0,0,0,1"|>,
              <|"e" -> 150, "exponents" -> "4,2,0,0,0"|>,
              <|"e" -> -300, "exponents" -> "4,1,0,1,0"|>,
              <|"e" -> -450, "exponents" -> "4,0,2,0,0"|>,
              <|"e" -> -1095, "exponents" -> "4,0,1,0,1"|>,
              <|"e" -> -960, "exponents" -> "4,0,0,2,0"|>,
              <|"e" -> -300, "exponents" -> "4,0,0,0,2"|>,
              <|"e" -> 1050, "exponents" -> "3,2,1,0,0"|>,
              <|"e" -> 885, "exponents" -> "3,2,0,0,1"|>,
              <|"e" -> 2820, "exponents" -> "3,1,1,1,0"|>,
              <|"e" -> 1500, "exponents" -> "3,1,0,1,1"|>,
              <|"e" -> 520, "exponents" -> "3,0,3,0,0"|>,
              <|"e" -> 900, "exponents" -> "3,0,2,0,1"|>,
              <|"e" -> -300, "exponents" -> "3,0,1,2,0"|>,
              <|"e" -> -150, "exponents" -> "3,0,1,0,2"|>,
              <|"e" -> 600, "exponents" -> "3,0,0,2,1"|>,
              <|"e" -> -5, "exponents" -> "3,0,0,0,3"|>,
              <|"e" -> -450, "exponents" -> "2,4,0,0,0"|>,
              <|"e" -> -315, "exponents" -> "2,3,0,1,0"|>,
              <|"e" -> -1710, "exponents" -> "2,2,2,0,0"|>,
              <|"e" -> -2250, "exponents" -> "2,2,1,0,1"|>,
              <|"e" -> -1350, "exponents" -> "2,2,0,2,0"|>,
              <|"e" -> -450, "exponents" -> "2,2,0,0,2"|>,
              <|"e" -> 900, "exponents" -> "2,1,2,1,0"|>,
              <|"e" -> -900, "exponents" -> "2,1,1,1,1"|>,
              <|"e" -> -900, "exponents" -> "2,1,0,3,0"|>,
              <|"e" -> -1845, "exponents" -> "2,1,0,1,2"|>,
              <|"e" -> -600, "exponents" -> "2,0,4,0,0"|>,
              <|"e" -> 600, "exponents" -> "2,0,3,0,1"|>,
              <|"e" -> 900, "exponents" -> "2,0,2,2,0"|>,
              <|"e" -> 1890, "exponents" -> "2,0,2,0,2"|>,
              <|"e" -> 630, "exponents" -> "2,0,1,2,1"|>,
              <|"e" -> -150, "exponents" -> "2,0,1,0,3"|>,
              <|"e" -> 990, "exponents" -> "2,0,0,4,0"|>,
              <|"e" -> -450, "exponents" -> "2,0,0,2,2"|>,
              <|"e" -> -300, "exponents" -> "2,0,0,0,4"|>,
              <|"e" -> 1305, "exponents" -> "1,4,1,0,0"|>,
              <|"e" -> 450, "exponents" -> "1,4,0,0,1"|>,
              <|"e" -> 900, "exponents" -> "1,3,1,1,0"|>,
              <|"e" -> 900, "exponents" -> "1,3,0,1,1"|>,
              <|"e" -> 600, "exponents" -> "1,2,3,0,0"|>,
              <|"e" -> -900, "exponents" -> "1,2,2,0,1"|>,
              <|"e" -> 1350, "exponents" -> "1,2,1,2,0"|>,
              <|"e" -> 630, "exponents" -> "1,2,1,0,2"|>,
              <|"e" -> 1755, "exponents" -> "1,2,0,2,1"|>,
              <|"e" -> 600, "exponents" -> "1,2,0,0,3"|>,
              <|"e" -> -1200, "exponents" -> "1,1,3,1,0"|>,
              <|"e" -> 360, "exponents" -> "1,1,2,1,1"|>,
              <|"e" -> -1980, "exponents" -> "1,1,1,3,0"|>,
              <|"e" -> -900, "exponents" -> "1,1,1,1,2"|>,
              <|"e" -> 900, "exponents" -> "1,1,0,3,1"|>,
              <|"e" -> 1500, "exponents" -> "1,1,0,1,3"|>,
              <|"e" -> -1320, "exponents" -> "1,0,4,0,1"|>,
              <|"e" -> 1560, "exponents" -> "1,0,3,2,0"|>,
              <|"e" -> 600, "exponents" -> "1,0,3,0,2"|>,
              <|"e" -> -900, "exponents" -> "1,0,2,2,1"|>,
              <|"e" -> 900, "exponents" -> "1,0,2,0,3"|>,
              <|"e" -> 450, "exponents" -> "1,0,1,4,0"|>,
              <|"e" -> -2250, "exponents" -> "1,0,1,2,2"|>,
              <|"e" -> -1095, "exponents" -> "1,0,1,0,4"|>,
              <|"e" -> 450, "exponents" -> "1,0,0,4,1"|>,
              <|"e" -> 885, "exponents" -> "1,0,0,2,3"|>,
              <|"e" -> 150, "exponents" -> "1,0,0,0,5"|>,
              <|"e" -> -324, "exponents" -> "0,6,0,0,0"|>,
              <|"e" -> -450, "exponents" -> "0,4,2,0,0"|>,
              <|"e" -> 450, "exponents" -> "0,4,1,0,1"|>,
              <|"e" -> 990, "exponents" -> "0,4,0,0,2"|>,
              <|"e" -> -900, "exponents" -> "0,3,2,1,0"|>,
              <|"e" -> -1980, "exponents" -> "0,3,1,1,1"|>,
              <|"e" -> -405, "exponents" -> "0,3,0,3,0"|>,
              <|"e" -> -900, "exponents" -> "0,3,0,1,2"|>,
              <|"e" -> 600, "exponents" -> "0,2,4,0,0"|>,
              <|"e" -> 1560, "exponents" -> "0,2,3,0,1"|>,
              <|"e" -> 1890, "exponents" -> "0,2,2,2,0"|>,
              <|"e" -> 900, "exponents" -> "0,2,2,0,2"|>,
              <|"e" -> 1350, "exponents" -> "0,2,1,2,1"|>,
              <|"e" -> -300, "exponents" -> "0,2,1,0,3"|>,
              <|"e" -> -1350, "exponents" -> "0,2,0,2,2"|>,
              <|"e" -> -960, "exponents" -> "0,2,0,0,4"|>,
              <|"e" -> -1320, "exponents" -> "0,1,4,1,0"|>,
              <|"e" -> -1200, "exponents" -> "0,1,3,1,1"|>,
              <|"e" -> -900, "exponents" -> "0,1,2,3,0"|>,
              <|"e" -> 900, "exponents" -> "0,1,2,1,2"|>,
              <|"e" -> 900, "exponents" -> "0,1,1,3,1"|>,
              <|"e" -> 2820, "exponents" -> "0,1,1,1,3"|>,
              <|"e" -> -315, "exponents" -> "0,1,0,3,2"|>,
              <|"e" -> -300, "exponents" -> "0,1,0,1,4"|>,
              <|"e" -> 176, "exponents" -> "0,0,6,0,0"|>,
              <|"e" -> 600, "exponents" -> "0,0,4,2,0"|>,
              <|"e" -> -600, "exponents" -> "0,0,4,0,2"|>,
              <|"e" -> 600, "exponents" -> "0,0,3,2,1"|>,
              <|"e" -> 520, "exponents" -> "0,0,3,0,3"|>,
              <|"e" -> -450, "exponents" -> "0,0,2,4,0"|>,
              <|"e" -> -1710, "exponents" -> "0,0,2,2,2"|>,
              <|"e" -> -450, "exponents" -> "0,0,2,0,4"|>,
              <|"e" -> 1305, "exponents" -> "0,0,1,4,1"|>,
              <|"e" -> 1050, "exponents" -> "0,0,1,2,3"|>,
              <|"e" -> -150, "exponents" -> "0,0,1,0,5"|>,
              <|"e" -> -324, "exponents" -> "0,0,0,6,0"|>,
              <|"e" -> -450, "exponents" -> "0,0,0,4,2"|>,
              <|"e" -> 150, "exponents" -> "0,0,0,2,4"|>,
              <|"e" -> 326, "exponents" -> "0,0,0,0,6"|>
            },
            "degree" -> 6
          |>,
          <|
            "components" -> {
              <|"e" -> 14, "exponents" -> "5,1,0,0,0"|>,
              <|"e" -> -6, "exponents" -> "5,0,0,1,0"|>,
              <|"e" -> 23, "exponents" -> "4,1,1,0,0"|>,
              <|"e" -> 14, "exponents" -> "4,1,0,0,1"|>,
              <|"e" -> -36, "exponents" -> "4,0,1,1,0"|>,
              <|"e" -> 8, "exponents" -> "4,0,0,1,1"|>,
              <|"e" -> -23, "exponents" -> "3,3,0,0,0"|>,
              <|"e" -> -34, "exponents" -> "3,2,0,1,0"|>,
              <|"e" -> 12, "exponents" -> "3,1,2,0,0"|>,
              <|"e" -> -12, "exponents" -> "3,1,1,0,1"|>,
              <|"e" -> -16, "exponents" -> "3,1,0,2,0"|>,
              <|"e" -> 15, "exponents" -> "3,1,0,0,2"|>,
              <|"e" -> -4, "exponents" -> "3,0,1,1,1"|>,
              <|"e" -> -20, "exponents" -> "3,0,0,3,0"|>,
              <|"e" -> -34, "exponents" -> "3,0,0,1,2"|>,
              <|"e" -> 18, "exponents" -> "2,3,1,0,0"|>,
              <|"e" -> -30, "exponents" -> "2,3,0,0,1"|>,
              <|"e" -> -66, "exponents" -> "2,2,1,1,0"|>,
              <|"e" -> -39, "exponents" -> "2,2,0,1,1"|>,
              <|"e" -> 56, "exponents" -> "2,1,3,0,0"|>,
              <|"e" -> -12, "exponents" -> "2,1,2,0,1"|>,
              <|"e" -> 42, "exponents" -> "2,1,1,2,0"|>,
              <|"e" -> 78, "exponents" -> "2,1,1,0,2"|>,
              <|"e" -> 96, "exponents" -> "2,1,0,2,1"|>,
              <|"e" -> -34, "exponents" -> "2,1,0,0,3"|>,
              <|"e" -> -24, "exponents" -> "2,0,3,1,0"|>,
              <|"e" -> 12, "exponents" -> "2,0,2,1,1"|>,
              <|"e" -> 24, "exponents" -> "2,0,1,3,0"|>,
              <|"e" -> 78, "exponents" -> "2,0,1,1,2"|>,
              <|"e" -> -36, "exponents" -> "2,0,0,3,1"|>,
              <|"e" -> 15, "exponents" -> "2,0,0,1,3"|>,
              <|"e" -> 12, "exponents" -> "1,5,0,0,0"|>,
              <|"e" -> 18, "exponents" -> "1,4,0,1,0"|>,
              <|"e" -> -12, "exponents" -> "1,3,2,0,0"|>,
              <|"e" -> 60, "exponents" -> "1,3,1,0,1"|>,
              <|"e" -> 15, "exponents" -> "1,3,0,2,0"|>,
              <|"e" -> -36, "exponents" -> "1,3,0,0,2"|>,
              <|"e" -> -12, "exponents" -> "1,2,2,1,0"|>,
              <|"e" -> 12, "exponents" -> "1,2,1,1,1"|>,
              <|"e" -> -30, "exponents" -> "1,2,0,3,0"|>,
              <|"e" -> 96, "exponents" -> "1,2,0,1,2"|>,
              <|"e" -> 8, "exponents" -> "1,1,4,0,0"|>,
              <|"e" -> -112, "exponents" -> "1,1,3,0,1"|>,
              <|"e" -> -12, "exponents" -> "1,1,2,2,0"|>,
              <|"e" -> 12, "exponents" -> "1,1,2,0,2"|>,
              <|"e" -> 12, "exponents" -> "1,1,1,2,1"|>,
              <|"e" -> -4, "exponents" -> "1,1,1,0,3"|>,
              <|"e" -> 18, "exponents" -> "1,1,0,4,0"|>,
              <|"e" -> -39, "exponents" -> "1,1,0,2,2"|>,
              <|"e" -> 8, "exponents" -> "1,1,0,0,4"|>,
              <|"e" -> -112, "exponents" -> "1,0,3,1,1"|>,
              <|"e" -> -12, "exponents" -> "1,0,2,1,2"|>,
              <|"e" -> 60, "exponents" -> "1,0,1,3,1"|>,
              <|"e" -> -12, "exponents" -> "1,0,1,1,3"|>,
              <|"e" -> -6, "exponents" -> "1,0,0,5,0"|>,
              <|"e" -> -30, "exponents" -> "1,0,0,3,2"|>,
              <|"e" -> 14, "exponents" -> "1,0,0,1,4"|>,
              <|"e" -> 12, "exponents" -> "0,5,1,0,0"|>,
              <|"e" -> -6, "exponents" -> "0,5,0,0,1"|>,
              <|"e" -> -9, "exponents" -> "0,4,1,1,0"|>,
              <|"e" -> 18, "exponents" -> "0,4,0,1,1"|>,
              <|"e" -> -8, "exponents" -> "0,3,3,0,0"|>,
              <|"e" -> -30, "exponents" -> "0,3,1,2,0"|>,
              <|"e" -> 24, "exponents" -> "0,3,1,0,2"|>,
              <|"e" -> -30, "exponents" -> "0,3,0,2,1"|>,
              <|"e" -> -20, "exponents" -> "0,3,0,0,3"|>,
              <|"e" -> 56, "exponents" -> "0,2,3,1,0"|>,
              <|"e" -> -12, "exponents" -> "0,2,2,1,1"|>,
              <|"e" -> -30, "exponents" -> "0,2,1,3,0"|>,
              <|"e" -> 42, "exponents" -> "0,2,1,1,2"|>,
              <|"e" -> 15, "exponents" -> "0,2,0,3,1"|>,
              <|"e" -> -16, "exponents" -> "0,2,0,1,3"|>,
              <|"e" -> 56, "exponents" -> "0,1,3,2,0"|>,
              <|"e" -> -24, "exponents" -> "0,1,3,0,2"|>,
              <|"e" -> -12, "exponents" -> "0,1,2,2,1"|>,
              <|"e" -> -9, "exponents" -> "0,1,1,4,0"|>,
              <|"e" -> -66, "exponents" -> "0,1,1,2,2"|>,
              <|"e" -> -36, "exponents" -> "0,1,1,0,4"|>,
              <|"e" -> 18, "exponents" -> "0,1,0,4,1"|>,
              <|"e" -> -34, "exponents" -> "0,1,0,2,3"|>,
              <|"e" -> -6, "exponents" -> "0,1,0,0,5"|>,
              <|"e" -> 8, "exponents" -> "0,0,4,1,1"|>,
              <|"e" -> -8, "exponents" -> "0,0,3,3,0"|>,
              <|"e" -> 56, "exponents" -> "0,0,3,1,2"|>,
              <|"e" -> -12, "exponents" -> "0,0,2,3,1"|>,
              <|"e" -> 12, "exponents" -> "0,0,2,1,3"|>,
              <|"e" -> 12, "exponents" -> "0,0,1,5,0"|>,
              <|"e" -> 18, "exponents" -> "0,0,1,3,2"|>,
              <|"e" -> 23, "exponents" -> "0,0,1,1,4"|>,
              <|"e" -> 12, "exponents" -> "0,0,0,5,1"|>,
              <|"e" -> -23, "exponents" -> "0,0,0,3,3"|>,
              <|"e" -> 14, "exponents" -> "0,0,0,1,5"|>
            },
            "degree" -> 6
          |>,
          <|
            "components" -> {
              <|"e" -> 132, "exponents" -> "7,0,0,0,0"|>,
              <|"e" -> 152, "exponents" -> "6,0,1,0,0"|>,
              <|"e" -> 204, "exponents" -> "6,0,0,0,1"|>,
              <|"e" -> -201, "exponents" -> "5,2,0,0,0"|>,
              <|"e" -> -984, "exponents" -> "5,1,0,1,0"|>,
              <|"e" -> -240, "exponents" -> "5,0,2,0,0"|>,
              <|"e" -> -204, "exponents" -> "5,0,1,0,1"|>,
              <|"e" -> 132, "exponents" -> "5,0,0,2,0"|>,
              <|"e" -> 9, "exponents" -> "5,0,0,0,2"|>,
              <|"e" -> 390, "exponents" -> "4,2,1,0,0"|>,
              <|"e" -> 30, "exponents" -> "4,2,0,0,1"|>,
              <|"e" -> -240, "exponents" -> "4,1,1,1,0"|>,
              <|"e" -> -60, "exponents" -> "4,1,0,1,1"|>,
              <|"e" -> 420, "exponents" -> "4,0,3,0,0"|>,
              <|"e" -> -30, "exponents" -> "4,0,2,0,1"|>,
              <|"e" -> -870, "exponents" -> "4,0,1,2,0"|>,
              <|"e" -> -510, "exponents" -> "4,0,1,0,2"|>,
              <|"e" -> -780, "exponents" -> "4,0,0,2,1"|>,
              <|"e" -> -150, "exponents" -> "4,0,0,0,3"|>,
              <|"e" -> 150, "exponents" -> "3,4,0,0,0"|>,
              <|"e" -> -420, "exponents" -> "3,3,0,1,0"|>,
              <|"e" -> 1140, "exponents" -> "3,2,2,0,0"|>,
              <|"e" -> 1110, "exponents" -> "3,2,1,0,1"|>,
              <|"e" -> -270, "exponents" -> "3,2,0,2,0"|>,
              <|"e" -> 240, "exponents" -> "3,2,0,0,2"|>,
              <|"e" -> 1320, "exponents" -> "3,1,2,1,0"|>,
              <|"e" -> 4440, "exponents" -> "3,1,1,1,1"|>,
              <|"e" -> 1200, "exponents" -> "3,1,0,3,0"|>,
              <|"e" -> 420, "exponents" -> "3,1,0,1,2"|>,
              <|"e" -> -200, "exponents" -> "3,0,4,0,0"|>,
              <|"e" -> -120, "exponents" -> "3,0,3,0,1"|>,
              <|"e" -> -480, "exponents" -> "3,0,2,2,0"|>,
              <|"e" -> 1380, "exponents" -> "3,0,2,0,2"|>,
              <|"e" -> 480, "exponents" -> "3,0,1,2,1"|>,
              <|"e" -> 610, "exponents" -> "3,0,1,0,3"|>,
              <|"e" -> -660, "exponents" -> "3,0,0,4,0"|>,
              <|"e" -> 150, "exponents" -> "3,0,0,2,2"|>,
              <|"e" -> -150, "exponents" -> "3,0,0,0,4"|>,
              <|"e" -> -1170, "exponents" -> "2,4,1,0,0"|>,
              <|"e" -> -495, "exponents" -> "2,4,0,0,1"|>,
              <|"e" -> -990, "exponents" -> "2,3,1,1,0"|>,
              <|"e" -> -180, "exponents" -> "2,3,0,1,1"|>,
              <|"e" -> -120, "exponents" -> "2,2,3,0,0"|>,
              <|"e" -> -900, "exponents" -> "2,2,2,0,1"|>,
              <|"e" -> -3240, "exponents" -> "2,2,1,2,0"|>,
              <|"e" -> -1440, "exponents" -> "2,2,1,0,2"|>,
              <|"e" -> 150, "exponents" -> "2,2,0,0,3"|>,
              <|"e" -> -120, "exponents" -> "2,1,3,1,0"|>,
              <|"e" -> -2520, "exponents" -> "2,1,2,1,1"|>,
              <|"e" -> 360, "exponents" -> "2,1,1,3,0"|>,
              <|"e" -> -2250, "exponents" -> "2,1,1,1,2"|>,
              <|"e" -> -720, "exponents" -> "2,1,0,3,1"|>,
              <|"e" -> 420, "exponents" -> "2,1,0,1,3"|>,
              <|"e" -> 48, "exponents" -> "2,0,5,0,0"|>,
              <|"e" -> -960, "exponents" -> "2,0,4,0,1"|>,
              <|"e" -> -840, "exponents" -> "2,0,3,2,0"|>,
              <|"e" -> -1080, "exponents" -> "2,0,3,0,2"|>,
              <|"e" -> 1260, "exponents" -> "2,0,2,2,1"|>,
              <|"e" -> 1380, "exponents" -> "2,0,2,0,3"|>,
              <|"e" -> 180, "exponents" -> "2,0,1,4,0"|>,
              <|"e" -> -1440, "exponents" -> "2,0,1,2,2"|>,
              <|"e" -> -510, "exponents" -> "2,0,1,0,4"|>,
              <|"e" -> 180, "exponents" -> "2,0,0,4,1"|>,
              <|"e" -> 240, "exponents" -> "2,0,0,2,3"|>,
              <|"e" -> 9, "exponents" -> "2,0,0,0,5"|>,
              <|"e" -> 396, "exponents" -> "1,6,0,0,0"|>,
              <|"e" -> 108, "exponents" -> "1,5,0,1,0"|>,
              <|"e" -> 450, "exponents" -> "1,4,2,0,0"|>,
              <|"e" -> -180, "exponents" -> "1,4,1,0,1"|>,
              <|"e" -> -270, "exponents" -> "1,4,0,2,0"|>,
              <|"e" -> 180, "exponents" -> "1,4,0,0,2"|>,
              <|"e" -> 2520, "exponents" -> "1,3,2,1,0"|>,
              <|"e" -> 1800, "exponents" -> "1,3,1,1,1"|>,
              <|"e" -> 180, "exponents" -> "1,3,0,3,0"|>,
              <|"e" -> -720, "exponents" -> "1,3,0,1,2"|>,
              <|"e" -> -960, "exponents" -> "1,2,4,0,0"|>,
              <|"e" -> 120, "exponents" -> "1,2,3,0,1"|>,
              <|"e" -> -1620, "exponents" -> "1,2,2,2,0"|>,
              <|"e" -> 1260, "exponents" -> "1,2,2,0,2"|>,
              <|"e" -> 4050, "exponents" -> "1,2,1,2,1"|>,
              <|"e" -> 480, "exponents" -> "1,2,1,0,3"|>,
              <|"e" -> 135, "exponents" -> "1,2,0,4,0"|>,
              <|"e" -> -780, "exponents" -> "1,2,0,0,4"|>,
              <|"e" -> 1920, "exponents" -> "1,1,4,1,0"|>,
              <|"e" -> -2400, "exponents" -> "1,1,3,1,1"|>,
              <|"e" -> 360, "exponents" -> "1,1,2,3,0"|>,
              <|"e" -> -2520, "exponents" -> "1,1,2,1,2"|>,
              <|"e" -> 1800, "exponents" -> "1,1,1,3,1"|>,
              <|"e" -> 4440, "exponents" -> "1,1,1,1,3"|>,
              <|"e" -> -216, "exponents" -> "1,1,0,5,0"|>,
              <|"e" -> -180, "exponents" -> "1,1,0,3,2"|>,
              <|"e" -> -60, "exponents" -> "1,1,0,1,4"|>,
              <|"e" -> 672, "exponents" -> "1,0,5,0,1"|>,
              <|"e" -> -600, "exponents" -> "1,0,4,2,0"|>,
              <|"e" -> -960, "exponents" -> "1,0,4,0,2"|>,
              <|"e" -> 120, "exponents" -> "1,0,3,2,1"|>,
              <|"e" -> -120, "exponents" -> "1,0,3,0,3"|>,
              <|"e" -> 720, "exponents" -> "1,0,2,4,0"|>,
              <|"e" -> -900, "exponents" -> "1,0,2,2,2"|>,
              <|"e" -> -30, "exponents" -> "1,0,2,0,4"|>,
              <|"e" -> -180, "exponents" -> "1,0,1,4,1"|>,
              <|"e" -> 1110, "exponents" -> "1,0,1,2,3"|>,
              <|"e" -> -204, "exponents" -> "1,0,1,0,5"|>,
              <|"e" -> 396, "exponents" -> "1,0,0,6,0"|>,
              <|"e" -> -495, "exponents" -> "1,0,0,4,2"|>,
              <|"e" -> 30, "exponents" -> "1,0,0,2,4"|>,
              <|"e" -> 204, "exponents" -> "1,0,0,0,6"|>,
              <|"e" -> -198, "exponents" -> "0,6,1,0,0"|>,
              <|"e" -> 396, "exponents" -> "0,6,0,0,1"|>,
              <|"e" -> -216, "exponents" -> "0,5,1,1,0"|>,
              <|"e" -> -216, "exponents" -> "0,5,0,1,1"|>,
              <|"e" -> 420, "exponents" -> "0,4,3,0,0"|>,
              <|"e" -> 720, "exponents" -> "0,4,2,0,1"|>,
              <|"e" -> -270, "exponents" -> "0,4,1,2,0"|>,
              <|"e" -> 180, "exponents" -> "0,4,1,0,2"|>,
              <|"e" -> 135, "exponents" -> "0,4,0,2,1"|>,
              <|"e" -> -660, "exponents" -> "0,4,0,0,3"|>,
              <|"e" -> 120, "exponents" -> "0,3,3,1,0"|>,
              <|"e" -> 360, "exponents" -> "0,3,2,1,1"|>,
              <|"e" -> -90, "exponents" -> "0,3,1,3,0"|>,
              <|"e" -> 360, "exponents" -> "0,3,1,1,2"|>,
              <|"e" -> 180, "exponents" -> "0,3,0,3,1"|>,
              <|"e" -> 1200, "exponents" -> "0,3,0,1,3"|>,
              <|"e" -> -48, "exponents" -> "0,2,5,0,0"|>,
              <|"e" -> -600, "exponents" -> "0,2,4,0,1"|>,
              <|"e" -> -1080, "exponents" -> "0,2,3,2,0"|>,
              <|"e" -> -840, "exponents" -> "0,2,3,0,2"|>,
              <|"e" -> -1620, "exponents" -> "0,2,2,2,1"|>,
              <|"e" -> -480, "exponents" -> "0,2,2,0,3"|>,
              <|"e" -> -270, "exponents" -> "0,2,1,4,0"|>,
              <|"e" -> -3240, "exponents" -> "0,2,1,2,2"|>,
              <|"e" -> -870, "exponents" -> "0,2,1,0,4"|>,
              <|"e" -> -270, "exponents" -> "0,2,0,4,1"|>,
              <|"e" -> -270, "exponents" -> "0,2,0,2,3"|>,
              <|"e" -> 132, "exponents" -> "0,2,0,0,5"|>,
              <|"e" -> 672, "exponents" -> "0,1,5,1,0"|>,
              <|"e" -> 1920, "exponents" -> "0,1,4,1,1"|>,
              <|"e" -> 120, "exponents" -> "0,1,3,3,0"|>,
              <|"e" -> -120, "exponents" -> "0,1,3,1,2"|>,
              <|"e" -> 2520, "exponents" -> "0,1,2,3,1"|>,
              <|"e" -> 1320, "exponents" -> "0,1,2,1,3"|>,
              <|"e" -> -216, "exponents" -> "0,1,1,5,0"|>,
              <|"e" -> -990, "exponents" -> "0,1,1,3,2"|>,
              <|"e" -> -240, "exponents" -> "0,1,1,1,4"|>,
              <|"e" -> 108, "exponents" -> "0,1,0,5,1"|>,
              <|"e" -> -420, "exponents" -> "0,1,0,3,3"|>,
              <|"e" -> -984, "exponents" -> "0,1,0,1,5"|>,
              <|"e" -> -64, "exponents" -> "0,0,7,0,0"|>,
              <|"e" -> -48, "exponents" -> "0,0,5,2,0"|>,
              <|"e" -> 48, "exponents" -> "0,0,5,0,2"|>,
              <|"e" -> -960, "exponents" -> "0,0,4,2,1"|>,
              <|"e" -> -200, "exponents" -> "0,0,4,0,3"|>,
              <|"e" -> 420, "exponents" -> "0,0,3,4,0"|>,
              <|"e" -> -120, "exponents" -> "0,0,3,2,2"|>,
              <|"e" -> 420, "exponents" -> "0,0,3,0,4"|>,
              <|"e" -> 450, "exponents" -> "0,0,2,4,1"|>,
              <|"e" -> 1140, "exponents" -> "0,0,2,2,3"|>,
              <|"e" -> -240, "exponents" -> "0,0,2,0,5"|>,
              <|"e" -> -198, "exponents" -> "0,0,1,6,0"|>,
              <|"e" -> -1170, "exponents" -> "0,0,1,4,2"|>,
              <|"e" -> 390, "exponents" -> "0,0,1,2,4"|>,
              <|"e" -> 152, "exponents" -> "0,0,1,0,6"|>,
              <|"e" -> 396, "exponents" -> "0,0,0,6,1"|>,
              <|"e" -> 150, "exponents" -> "0,0,0,4,3"|>,
              <|"e" -> -201, "exponents" -> "0,0,0,2,5"|>,
              <|"e" -> 132, "exponents" -> "0,0,0,0,7"|>
            },
            "degree" -> 7
          |>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/I#/subduction_unitary/levels/3/symmetric/generating_function/denominator",
          "numerator" -> "rotation/I#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients"
        |>
      |>
    },
    "multipoles" -> {
      <|
        "J" -> 0,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/0/A1g"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/1/A1g"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/2/A1g"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/3/A1g"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/4/A1g"
      |>,
      <|
        "J" -> 0,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/0/A1g"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/1/A1g"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/2/A1g"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/3/A1g"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/4/A1g"
      |>,
      <|
        "J" -> 0,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/0/A1u"
      |>,
      <|
        "J" -> 1,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/1/A1u"
      |>,
      <|
        "J" -> 2,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/2/A1u"
      |>,
      <|
        "J" -> 3,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/3/A1u"
      |>,
      <|
        "J" -> 4,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/4/A1u"
      |>,
      <|
        "J" -> 0,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/0/A1u"
      |>,
      <|
        "J" -> 1,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/1/A1u"
      |>,
      <|
        "J" -> 2,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/2/A1u"
      |>,
      <|
        "J" -> 3,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/g/table/3/A1u"
      |>,
      <|
        "J" -> 4,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Ih#/subduction_o3/parities/u/table/4/A1u"
      |>
    },
    "rings" -> <|
      "axial_even" -> "rotation/I#/invariants",
      "axial_odd" -> "rotation/Ih#/invariants",
      "polar_even" -> "rotation/Ih#/invariants",
      "polar_odd" -> "rotation/I#/invariants"
    |>,
    "two_vectors" -> <|
      "counts" -> "rotation/Ih#/invariants/vector_pairs/0/counts",
      "kinds" -> {"polar_even", "axial_odd"},
      "polynomials" -> "rotation/Ih#/invariants/vector_pairs/0/polynomials"
    |>,
    "vector_pairs" -> {
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_even", "polar_even"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_even", "polar_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_even", "axial_even"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_odd", "polar_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_odd", "axial_even"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_odd", "axial_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/2/counts",
        "kinds" -> {"axial_even", "axial_even"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/2/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"axial_even", "axial_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/2/counts",
        "kinds" -> {"axial_odd", "axial_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/2/polynomials"
      |>
    }
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/Ih-I.json.gz",
    "levels" -> {
      <|
        "case" -> "a",
        "dimension" -> 1,
        "kramers" -> False,
        "level" -> "A1",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|
          "first_rank_splitting" -> <||>,
          "g_matrix_rank" -> 0,
          "operator_span" -> 0,
          "splits_first_order" -> <||>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 0, 0, 0}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {1, 0, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {6, 10}, "numerator" -> {1}|>,
          "electric-toroidal" -> <|
            "denominator" -> {6, 10},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "magnetic" -> <|"denominator" -> {6, 10}, "numerator" -> {1}|>,
          "magnetic-toroidal" -> <|
            "denominator" -> {6, 10},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "T1",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 1|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|"electric" -> {1, 2}, "magnetic" -> {1, 2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 1, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {1, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
          "electric-toroidal" -> <|
            "denominator" -> {4, 10},
            "numerator" -> {0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1}
          |>,
          "magnetic" -> <|"denominator" -> {4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|
            "denominator" -> {4, 10},
            "numerator" -> {0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1}
          |>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "T2",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 2|>,
          "g_matrix_rank" -> 0,
          "operator_span" -> 0,
          "splits_first_order" -> <|"electric" -> {2}, "magnetic" -> {2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 1, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {1, 0, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 1, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 1, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 4,
        "kramers" -> False,
        "level" -> "G",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Gg", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 1|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|"electric" -> {1, 2}, "magnetic" -> {1, 2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 1, 1, 2}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>,
          "magnetic" -> <|"count" -> {1, 1, 1, 1, 2}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|
            "denominator" -> {2, 30},
            "numerator" -> {1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1}
          |>,
          "electric-toroidal" -> <|
            "denominator" -> {2, 30},
            "numerator" -> {0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1}
          |>,
          "magnetic" -> <|
            "denominator" -> {2, 30},
            "numerator" -> {1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1}
          |>,
          "magnetic-toroidal" -> <|
            "denominator" -> {2, 30},
            "numerator" -> {0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1}
          |>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 5,
        "kramers" -> False,
        "level" -> "H",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Gg", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 2|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>,
            <|"irrep" -> "Gu", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|"electric" -> {1, 2}, "magnetic" -> {1, 2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 2, 2, 3}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 1, 1}|>,
          "magnetic" -> <|"count" -> {1, 1, 2, 2, 3}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 1, 1, 1, 1, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 1, 1, 1, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "D(1)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 1|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|"electric" -> {1, 2}, "magnetic" -> {1, 2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 1, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {1, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
          "electric-toroidal" -> <|
            "denominator" -> {4, 10},
            "numerator" -> {0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1}
          |>,
          "magnetic" -> <|"denominator" -> {4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|
            "denominator" -> {4, 10},
            "numerator" -> {0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 5,
        "kramers" -> False,
        "level" -> "D(2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Gg", "multiplicity" -> 1|>,
            <|"irrep" -> "Hg", "multiplicity" -> 2|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>,
            <|"irrep" -> "Gu", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|"electric" -> {1, 2}, "magnetic" -> {1, 2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 2, 2, 3}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 1, 1}|>,
          "magnetic" -> <|"count" -> {1, 1, 2, 2, 3}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 1, 1, 1, 1, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {0, 0, 0, 1, 1, 1, 1, 1}|>
        |>
      |>
    }
  |>,
  "level_operators" -> {
    <|
      "corepresentation" -> "T1",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Hg", "multiplicity" -> 1|>,
        <|"irrep" -> "T1u", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "T2",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Hg", "multiplicity" -> 1|>,
        <|"irrep" -> "T2u", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "G",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Gg", "multiplicity" -> 1|>,
        <|"irrep" -> "Hg", "multiplicity" -> 1|>,
        <|"irrep" -> "T1u", "multiplicity" -> 1|>,
        <|"irrep" -> "T2u", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "H",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Gg", "multiplicity" -> 1|>,
        <|"irrep" -> "Hg", "multiplicity" -> 2|>,
        <|"irrep" -> "T1u", "multiplicity" -> 1|>,
        <|"irrep" -> "T2u", "multiplicity" -> 1|>,
        <|"irrep" -> "Gu", "multiplicity" -> 1|>
      }
    |>
  },
  "orbifold" -> <|
    "G" -> "rotation/Ih#/orbifold",
    "H" -> "rotation/I#/orbifold",
    "images" -> <|
      "axial_even" -> "rotation/I#/orbifold",
      "axial_odd" -> "rotation/Ih#/orbifold",
      "polar_even" -> "rotation/Ih#/orbifold",
      "polar_odd" -> "rotation/I#/orbifold"
    |>
  |>,
  "permutation_representations" -> "rotation/Ih#/permutation_representations",
  "representative" -> 60,
  "schema" -> "point-group-atlas/magnetic/group/1",
  "signs" -> {
    <|"class" -> "E", "elements" -> {0}, "sign" -> 1|>,
    <|
      "class" -> "C5",
      "elements" -> {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12},
      "sign" -> 1
    |>,
    <|
      "class" -> "C52",
      "elements" -> {13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24},
      "sign" -> 1
    |>,
    <|
      "class" -> "C3",
      "elements" -> {25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44},
      "sign" -> 1
    |>,
    <|
      "class" -> "C2",
      "elements" -> {45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
      "sign" -> 1
    |>,
    <|"class" -> "i", "elements" -> {60}, "sign" -> -1|>,
    <|
      "class" -> "S103",
      "elements" -> {61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72},
      "sign" -> -1
    |>,
    <|
      "class" -> "S10",
      "elements" -> {73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84},
      "sign" -> -1
    |>,
    <|
      "class" -> "S6",
      "elements" -> {85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104},
      "sign" -> -1
    |>,
    <|
      "class" -> "s",
      "elements" -> {105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119},
      "sign" -> -1
    |>
  },
  "splitting" -> {
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "A1",
          "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>}
        |>
      },
      "irrep" -> "A1g",
      "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "T1",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> 1, "i" -> 3|>}|>
          }
        |>
      },
      "irrep" -> "T1g",
      "terms" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "T2",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> 1, "i" -> 3|>}|>
          }
        |>
      },
      "irrep" -> "T2g",
      "terms" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "G",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> 1, "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> 1, "i" -> 4|>}|>
          }
        |>
      },
      "irrep" -> "Gg",
      "terms" -> {<|"corepresentation" -> "G", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "H",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> 1, "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> 1, "i" -> 4|>}|>,
            <|"mu" -> 5, "terms" -> {<|"e" -> 1, "i" -> 5|>}|>
          }
        |>
      },
      "irrep" -> "Hg",
      "terms" -> {<|"corepresentation" -> "H", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "A1",
          "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>}
        |>
      },
      "irrep" -> "A1u",
      "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "T1",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 3|>}|>
          }
        |>
      },
      "irrep" -> "T1u",
      "terms" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "T2",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 3|>}|>
          }
        |>
      },
      "irrep" -> "T2u",
      "terms" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "G",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 4|>}|>
          }
        |>
      },
      "irrep" -> "Gu",
      "terms" -> {<|"corepresentation" -> "G", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "H",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 4|>}|>,
            <|"mu" -> 5, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 5|>}|>
          }
        |>
      },
      "irrep" -> "Hu",
      "terms" -> {<|"corepresentation" -> "H", "multiplicity" -> 1|>}
    |>
  },
  "subduction_basis" -> <|
    "enumerated" -> <|
      "J_max" -> 10,
      "J_min" -> 0,
      "block_count" -> 33,
      "blocks" -> {
        <|
          "J" -> 0,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 1|>}
        |>,
        <|
          "J" -> 1,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"m" -> -1, "q" -> {1, 1}|>, <|"m" -> 1, "q" -> {-1, 1}|>},
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|"components" -> {<|"e" -> -1, "m" -> -1|>, <|"e" -> -1, "m" -> 1|>}, "mu" -> 2|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "m" -> 0|>}, "mu" -> 3|>
          }
        |>,
        <|
          "J" -> 2,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (2 + -6 Exp[2 Pi I/60] + 2 Exp[2 Pi I 2/60] + -4 Exp[2 Pi I 4/60] + 9 Exp[2 Pi I 5/60] + -4 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + -2 Exp[2 Pi I 8/60] + 6 Exp[2 Pi I 9/60] + -2 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 11/60] + -6 Exp[2 Pi I 13/60] + 4 Exp[2 Pi I 14/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-8 + 4 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + 16 Exp[2 Pi I 4/60] + 4 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 6/60] + 4 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + -4 Exp[2 Pi I 9/60] + 8 Exp[2 Pi I 10/60] + -4 Exp[2 Pi I 11/60] + -4 Exp[2 Pi I 13/60] + -16 Exp[2 Pi I 14/60] + -4 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> 18 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (-8 + -4 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + 16 Exp[2 Pi I 4/60] + -4 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 6/60] + -4 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + 4 Exp[2 Pi I 9/60] + 8 Exp[2 Pi I 10/60] + 4 Exp[2 Pi I 11/60] + 4 Exp[2 Pi I 13/60] + -16 Exp[2 Pi I 14/60] + 4 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-2 + -6 Exp[2 Pi I/60] + -2 Exp[2 Pi I 2/60] + 4 Exp[2 Pi I 4/60] + 9 Exp[2 Pi I 5/60] + 4 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + 2 Exp[2 Pi I 8/60] + 6 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 11/60] + -6 Exp[2 Pi I 13/60] + -4 Exp[2 Pi I 14/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-2 Exp[2 Pi I/60] + Exp[2 Pi I 7/60] + 2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 11/60] + -1 Exp[2 Pi I 13/60] + -2 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|"e" -> (4 Exp[2 Pi I/12] + -4 Exp[2 Pi I 3/12]), "m" -> -1|>,
                <|
                  "e" -> (4 Exp[2 Pi I/60] + -4 Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 7/60] + -4 Exp[2 Pi I 9/60] + -4 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60]),
                  "m" -> 0
                |>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 4 Exp[2 Pi I 3/12]), "m" -> 1|>,
                <|
                  "e" -> (-2 Exp[2 Pi I/60] + Exp[2 Pi I 7/60] + 2 Exp[2 Pi I 9/60] + -2 Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 11/60] + -1 Exp[2 Pi I 13/60] + -2 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]), "m" -> -2|>,
                <|"e" -> -4 Exp[2 Pi I 3/8], "m" -> -1|>,
                <|"e" -> -4 Exp[2 Pi I/8], "m" -> 1|>,
                <|"e" -> (Exp[2 Pi I/8] + Exp[2 Pi I 3/8]), "m" -> 2|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-2 + Exp[2 Pi I/60] + Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 10/60] + -1 Exp[2 Pi I 11/60] + -1 Exp[2 Pi I 13/60] + Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|"e" -> 4 Exp[2 Pi I/12], "m" -> -1|>,
                <|
                  "e" -> (-2 Exp[2 Pi I/60] + -4 Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 7/60] + 2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + 6 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|"e" -> -4 Exp[2 Pi I/12], "m" -> 1|>,
                <|
                  "e" -> (2 + Exp[2 Pi I/60] + Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 9/60] + -2 Exp[2 Pi I 10/60] + -1 Exp[2 Pi I 11/60] + -1 Exp[2 Pi I 13/60] + Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (2 + 2 Exp[2 Pi I 2/60] + 2 Exp[2 Pi I 4/60] + 9 Exp[2 Pi I 5/60] + 2 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + -2 Exp[2 Pi I 8/60] + -2 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 13/60] + -2 Exp[2 Pi I 14/60] + -9 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-8 + -8 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + -8 Exp[2 Pi I 4/60] + 4 Exp[2 Pi I 5/60] + -8 Exp[2 Pi I 6/60] + 4 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + 8 Exp[2 Pi I 9/60] + 8 Exp[2 Pi I 10/60] + 8 Exp[2 Pi I 11/60] + -4 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 14/60] + -4 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (18 Exp[2 Pi I/12] + -18 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|
                  "e" -> (-8 + 8 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + -8 Exp[2 Pi I 4/60] + -4 Exp[2 Pi I 5/60] + -8 Exp[2 Pi I 6/60] + -4 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + -8 Exp[2 Pi I 9/60] + 8 Exp[2 Pi I 10/60] + -8 Exp[2 Pi I 11/60] + 4 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 14/60] + 4 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-2 + -2 Exp[2 Pi I 2/60] + -2 Exp[2 Pi I 4/60] + 9 Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + 2 Exp[2 Pi I 8/60] + 2 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 13/60] + 2 Exp[2 Pi I 14/60] + -9 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 3,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -3|>,
                <|
                  "e" -> (-12 Exp[2 Pi I 3/20] + 21 Exp[2 Pi I 5/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (12 Exp[2 Pi I 3/20] + -21 Exp[2 Pi I 5/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 3|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -3|>,
                <|"e" -> (9 + -12 Exp[2 Pi I 2/5] + -12 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (9 + -12 Exp[2 Pi I 2/5] + -12 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> -1, "m" -> 3|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -3 Exp[2 Pi I/4], "m" -> -2|>,
                <|
                  "e" -> (4 Exp[2 Pi I 3/20] + -2 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|"e" -> -3 Exp[2 Pi I/4], "m" -> 2|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 3,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (3 + 7 Exp[2 Pi I/20] + Exp[2 Pi I 2/20] + Exp[2 Pi I 3/20] + 3 Exp[2 Pi I 4/20] + 6 Exp[2 Pi I 5/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (4 + -16 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + -8 Exp[2 Pi I 3/20] + 4 Exp[2 Pi I 4/20] + -8 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-25 + 5 Exp[2 Pi I/20] + -15 Exp[2 Pi I 2/20] + -5 Exp[2 Pi I 3/20] + -25 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -20 Exp[2 Pi I 3/5], "m" -> 0|>,
                <|
                  "e" -> (25 + 5 Exp[2 Pi I/20] + 15 Exp[2 Pi I 2/20] + -5 Exp[2 Pi I 3/20] + 25 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (4 + 16 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + 8 Exp[2 Pi I 3/20] + 4 Exp[2 Pi I 4/20] + 8 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-3 + 7 Exp[2 Pi I/20] + -1 Exp[2 Pi I 2/20] + Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 4/20] + 6 Exp[2 Pi I 5/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-1 Exp[2 Pi I/20] + 7 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + -11 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + 7 Exp[2 Pi I 6/20] + -1 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (12 Exp[2 Pi I/20] + -4 Exp[2 Pi I 2/20] + -4 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + -4 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 6/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-15 Exp[2 Pi I/20] + -5 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + -15 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -20 Exp[2 Pi I/5], "m" -> 0|>,
                <|
                  "e" -> (-15 Exp[2 Pi I/20] + 5 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + 5 Exp[2 Pi I 6/20] + -15 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-12 Exp[2 Pi I/20] + -4 Exp[2 Pi I 2/20] + 4 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 6/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-1 Exp[2 Pi I/20] + -7 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + 11 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + -7 Exp[2 Pi I 6/20] + -1 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-7 + -1 Exp[2 Pi I/20] + 7 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 6/20] + -1 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (4 + 12 Exp[2 Pi I/20] + -4 Exp[2 Pi I 2/20] + -24 Exp[2 Pi I 3/20] + 16 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (5 + -15 Exp[2 Pi I/20] + -5 Exp[2 Pi I 2/20] + 30 Exp[2 Pi I 3/20] + -25 Exp[2 Pi I 5/20] + 5 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-20 + -20 Exp[2 Pi I/5] + -20 Exp[2 Pi I 2/5] + -20 Exp[2 Pi I 3/5]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-5 + -15 Exp[2 Pi I/20] + 5 Exp[2 Pi I 2/20] + 30 Exp[2 Pi I 3/20] + -25 Exp[2 Pi I 5/20] + 5 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (4 + -12 Exp[2 Pi I/20] + -4 Exp[2 Pi I 2/20] + 24 Exp[2 Pi I 3/20] + -16 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (7 + -1 Exp[2 Pi I/20] + -7 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 6/20] + -1 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-4 + 7 Exp[2 Pi I/20] + Exp[2 Pi I 2/20] + -4 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 4/20] + Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 6/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-2 + -16 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + 12 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + -8 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + 24 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (40 + 5 Exp[2 Pi I/20] + -15 Exp[2 Pi I 2/20] + 15 Exp[2 Pi I 4/20] + -5 Exp[2 Pi I 5/20] + -40 Exp[2 Pi I 6/20]),
                  "m" -> -1
                |>,
                <|"e" -> 20 Exp[2 Pi I 2/5], "m" -> 0|>,
                <|
                  "e" -> (-40 + 5 Exp[2 Pi I/20] + 15 Exp[2 Pi I 2/20] + -15 Exp[2 Pi I 4/20] + -5 Exp[2 Pi I 5/20] + 40 Exp[2 Pi I 6/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-2 + 16 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + -12 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + 8 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (4 + 7 Exp[2 Pi I/20] + -1 Exp[2 Pi I 2/20] + -4 Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 6/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (2 Exp[2 Pi I/20] + 5 Exp[2 Pi I 2/20] + -4 Exp[2 Pi I 3/20] + 6 Exp[2 Pi I 5/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (14 + -18 Exp[2 Pi I/20] + -12 Exp[2 Pi I 2/20] + -2 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 4/20] + -16 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-28 Exp[2 Pi I 3/20] + 28 Exp[2 Pi I 5/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (14 + -14 Exp[2 Pi I/20] + 28 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 4/20]),
                  "m" -> -1
                |>,
                <|"e" -> -70 Exp[2 Pi I 3/5], "m" -> 0|>,
                <|
                  "e" -> (-14 + -14 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (28 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 5/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-14 + -18 Exp[2 Pi I/20] + 12 Exp[2 Pi I 2/20] + -2 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20] + -16 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-2 Exp[2 Pi I/20] + 5 Exp[2 Pi I 2/20] + 4 Exp[2 Pi I 3/20] + -6 Exp[2 Pi I 5/20] + 3 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-3 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + 8 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 4/20] + 8 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + -10 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> 14 Exp[2 Pi I/5], "m" -> -2|>,
                <|
                  "e" -> (14 Exp[2 Pi I/20] + 42 Exp[2 Pi I 2/20] + -70 Exp[2 Pi I 4/20] + 42 Exp[2 Pi I 6/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-42 Exp[2 Pi I/20] + 14 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 5/20] + -42 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-14 Exp[2 Pi I/20] + 42 Exp[2 Pi I 2/20] + -70 Exp[2 Pi I 4/20] + 42 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -14 Exp[2 Pi I/5], "m" -> 2|>,
                <|
                  "e" -> (10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -8 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 4/20] + -8 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + 10 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-3 Exp[2 Pi I/20] + 2 Exp[2 Pi I 2/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 4/20] + Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (2 + -3 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + 6 Exp[2 Pi I 3/20] + -4 Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (10 + -10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + 20 Exp[2 Pi I 3/20] + -18 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (14 + 14 Exp[2 Pi I/5] + 14 Exp[2 Pi I 2/5] + 14 Exp[2 Pi I 3/5]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-42 + 14 Exp[2 Pi I/20] + 42 Exp[2 Pi I 2/20] + -28 Exp[2 Pi I 3/20] + 14 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-42 Exp[2 Pi I/20] + 84 Exp[2 Pi I 3/20] + -56 Exp[2 Pi I 5/20] + 28 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-42 + -14 Exp[2 Pi I/20] + 42 Exp[2 Pi I 2/20] + 28 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 6/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-14 + -14 Exp[2 Pi I/5] + -14 Exp[2 Pi I 2/5] + -14 Exp[2 Pi I 3/5]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (10 + 10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -20 Exp[2 Pi I 3/20] + 18 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 6/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-2 + -3 Exp[2 Pi I/20] + 2 Exp[2 Pi I 2/20] + 6 Exp[2 Pi I 3/20] + -4 Exp[2 Pi I 5/20] + Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (5 + -2 Exp[2 Pi I/20] + -5 Exp[2 Pi I 2/20] + -1 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (2 + 18 Exp[2 Pi I/20] + 12 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + -12 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + -20 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-14 Exp[2 Pi I 3/20] + 28 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (42 + 14 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + 28 Exp[2 Pi I 4/20] + 14 Exp[2 Pi I 5/20] + -42 Exp[2 Pi I 6/20] + -28 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -70 Exp[2 Pi I 2/5], "m" -> 0|>,
                <|
                  "e" -> (-42 + 14 Exp[2 Pi I/20] + 28 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 4/20] + 14 Exp[2 Pi I 5/20] + 42 Exp[2 Pi I 6/20] + -28 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (14 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 5/20] + 28 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-2 + 18 Exp[2 Pi I/20] + -12 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + 12 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + -20 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (5 + 2 Exp[2 Pi I/20] + -5 Exp[2 Pi I 2/20] + Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + -4 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (24 + 4 Exp[2 Pi I 2/60] + -8 Exp[2 Pi I 4/60] + 57 Exp[2 Pi I 5/60] + -8 Exp[2 Pi I 6/60] + -4 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 10/60] + 8 Exp[2 Pi I 14/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (176 + 32 Exp[2 Pi I/60] + 80 Exp[2 Pi I 2/60] + -160 Exp[2 Pi I 4/60] + 24 Exp[2 Pi I 5/60] + -160 Exp[2 Pi I 6/60] + 32 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 8/60] + -32 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + -32 Exp[2 Pi I 11/60] + -32 Exp[2 Pi I 13/60] + 160 Exp[2 Pi I 14/60] + -16 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-128 + 216 Exp[2 Pi I/60] + -72 Exp[2 Pi I 2/60] + 144 Exp[2 Pi I 4/60] + 180 Exp[2 Pi I 5/60] + 144 Exp[2 Pi I 6/60] + -216 Exp[2 Pi I 7/60] + 72 Exp[2 Pi I 8/60] + -216 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + -216 Exp[2 Pi I 11/60] + 216 Exp[2 Pi I 13/60] + -144 Exp[2 Pi I 14/60] + 216 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (208 + 64 Exp[2 Pi I/60] + -16 Exp[2 Pi I 2/60] + 32 Exp[2 Pi I 4/60] + -104 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 6/60] + 64 Exp[2 Pi I 7/60] + 16 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 9/60] + 240 Exp[2 Pi I 10/60] + -64 Exp[2 Pi I 11/60] + -64 Exp[2 Pi I 13/60] + -32 Exp[2 Pi I 14/60] + 272 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> -570 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (208 + -64 Exp[2 Pi I/60] + -16 Exp[2 Pi I 2/60] + 32 Exp[2 Pi I 4/60] + 104 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 6/60] + -64 Exp[2 Pi I 7/60] + 16 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 9/60] + 240 Exp[2 Pi I 10/60] + 64 Exp[2 Pi I 11/60] + 64 Exp[2 Pi I 13/60] + -32 Exp[2 Pi I 14/60] + -272 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (128 + 216 Exp[2 Pi I/60] + 72 Exp[2 Pi I 2/60] + -144 Exp[2 Pi I 4/60] + 180 Exp[2 Pi I 5/60] + -144 Exp[2 Pi I 6/60] + -216 Exp[2 Pi I 7/60] + -72 Exp[2 Pi I 8/60] + -216 Exp[2 Pi I 9/60] + -16 Exp[2 Pi I 10/60] + -216 Exp[2 Pi I 11/60] + 216 Exp[2 Pi I 13/60] + 144 Exp[2 Pi I 14/60] + 216 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (176 + -32 Exp[2 Pi I/60] + 80 Exp[2 Pi I 2/60] + -160 Exp[2 Pi I 4/60] + -24 Exp[2 Pi I 5/60] + -160 Exp[2 Pi I 6/60] + -32 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 8/60] + 32 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 11/60] + 32 Exp[2 Pi I 13/60] + 160 Exp[2 Pi I 14/60] + 16 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-24 + -4 Exp[2 Pi I 2/60] + 8 Exp[2 Pi I 4/60] + 57 Exp[2 Pi I 5/60] + 8 Exp[2 Pi I 6/60] + 4 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 10/60] + -8 Exp[2 Pi I 14/60]),
                  "m" -> 4
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (4 + 4 Exp[2 Pi I/60] + 4 Exp[2 Pi I 2/60] + -4 Exp[2 Pi I 4/60] + Exp[2 Pi I 5/60] + -4 Exp[2 Pi I 6/60] + -2 Exp[2 Pi I 7/60] + -4 Exp[2 Pi I 8/60] + -4 Exp[2 Pi I 9/60] + -4 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + 4 Exp[2 Pi I 14/60] + 5 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|"e" -> (8 Exp[2 Pi I/12] + -8 Exp[2 Pi I 3/12]), "m" -> -3|>,
                <|
                  "e" -> (-8 + -32 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + 8 Exp[2 Pi I 4/60] + 4 Exp[2 Pi I 5/60] + 8 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + 32 Exp[2 Pi I 9/60] + -16 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + -8 Exp[2 Pi I 14/60] + -28 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (8 Exp[2 Pi I 5/60] + -32 Exp[2 Pi I 7/60] + 32 Exp[2 Pi I 13/60] + -8 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-40 Exp[2 Pi I/60] + -10 Exp[2 Pi I 5/60] + 20 Exp[2 Pi I 7/60] + 40 Exp[2 Pi I 9/60] + 40 Exp[2 Pi I 11/60] + -20 Exp[2 Pi I 13/60] + -50 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-8 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 7/60] + -32 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (8 + -32 Exp[2 Pi I/60] + 8 Exp[2 Pi I 2/60] + -8 Exp[2 Pi I 4/60] + 4 Exp[2 Pi I 5/60] + -8 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 7/60] + -8 Exp[2 Pi I 8/60] + 32 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 14/60] + -28 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|"e" -> (-8 Exp[2 Pi I/12] + 8 Exp[2 Pi I 3/12]), "m" -> 3|>,
                <|
                  "e" -> (-4 + 4 Exp[2 Pi I/60] + -4 Exp[2 Pi I 2/60] + 4 Exp[2 Pi I 4/60] + Exp[2 Pi I 5/60] + 4 Exp[2 Pi I 6/60] + -2 Exp[2 Pi I 7/60] + 4 Exp[2 Pi I 8/60] + -4 Exp[2 Pi I 9/60] + -4 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + -4 Exp[2 Pi I 14/60] + 5 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (2 + 2 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + -2 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (4 Exp[2 Pi I 3/20] + -2 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-6 + -2 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (6 + -2 Exp[2 Pi I 3/20] + -2 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-4 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-2 + 2 Exp[2 Pi I 3/20] + -2 Exp[2 Pi I 4/20] + -2 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 4|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-2 Exp[2 Pi I/60] + 4 Exp[2 Pi I 2/60] + Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 7/60] + -4 Exp[2 Pi I 8/60] + 2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + -4 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|"e" -> 8 Exp[2 Pi I/12], "m" -> -3|>,
                <|
                  "e" -> (16 + 16 Exp[2 Pi I/60] + -8 Exp[2 Pi I 2/60] + 4 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 7/60] + 8 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 9/60] + -16 Exp[2 Pi I 10/60] + -16 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (32 Exp[2 Pi I/60] + 8 Exp[2 Pi I 5/60] + -32 Exp[2 Pi I 7/60] + -32 Exp[2 Pi I 9/60] + -32 Exp[2 Pi I 11/60] + 32 Exp[2 Pi I 13/60] + 32 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (20 Exp[2 Pi I/60] + -10 Exp[2 Pi I 5/60] + 20 Exp[2 Pi I 7/60] + -20 Exp[2 Pi I 9/60] + -20 Exp[2 Pi I 11/60] + -20 Exp[2 Pi I 13/60] + 40 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-32 Exp[2 Pi I/60] + -8 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 7/60] + 32 Exp[2 Pi I 9/60] + 32 Exp[2 Pi I 11/60] + -32 Exp[2 Pi I 13/60] + -32 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-16 + 16 Exp[2 Pi I/60] + 8 Exp[2 Pi I 2/60] + 4 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 7/60] + -8 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + -16 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + 8 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|"e" -> -8 Exp[2 Pi I/12], "m" -> 3|>,
                <|
                  "e" -> (-2 Exp[2 Pi I/60] + -4 Exp[2 Pi I 2/60] + Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 7/60] + 4 Exp[2 Pi I 8/60] + 2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + -4 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-36 + 4 Exp[2 Pi I 2/60] + 4 Exp[2 Pi I 4/60] + 57 Exp[2 Pi I 5/60] + 4 Exp[2 Pi I 6/60] + -4 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 10/60] + -4 Exp[2 Pi I 14/60] + -57 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-112 + -64 Exp[2 Pi I/60] + 80 Exp[2 Pi I 2/60] + 80 Exp[2 Pi I 4/60] + 24 Exp[2 Pi I 5/60] + 80 Exp[2 Pi I 6/60] + 32 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + 64 Exp[2 Pi I 11/60] + -32 Exp[2 Pi I 13/60] + -80 Exp[2 Pi I 14/60] + -40 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (40 + -72 Exp[2 Pi I 2/60] + -72 Exp[2 Pi I 4/60] + 180 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 6/60] + -216 Exp[2 Pi I 7/60] + 72 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 10/60] + 216 Exp[2 Pi I 13/60] + 72 Exp[2 Pi I 14/60] + -180 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-464 + -128 Exp[2 Pi I/60] + -16 Exp[2 Pi I 2/60] + -16 Exp[2 Pi I 4/60] + -104 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 6/60] + 64 Exp[2 Pi I 7/60] + 16 Exp[2 Pi I 8/60] + 128 Exp[2 Pi I 9/60] + 240 Exp[2 Pi I 10/60] + 128 Exp[2 Pi I 11/60] + -64 Exp[2 Pi I 13/60] + 16 Exp[2 Pi I 14/60] + -232 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (-570 Exp[2 Pi I/12] + 570 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|
                  "e" -> (-464 + 128 Exp[2 Pi I/60] + -16 Exp[2 Pi I 2/60] + -16 Exp[2 Pi I 4/60] + 104 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 6/60] + -64 Exp[2 Pi I 7/60] + 16 Exp[2 Pi I 8/60] + -128 Exp[2 Pi I 9/60] + 240 Exp[2 Pi I 10/60] + -128 Exp[2 Pi I 11/60] + 64 Exp[2 Pi I 13/60] + 16 Exp[2 Pi I 14/60] + 232 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-40 + 72 Exp[2 Pi I 2/60] + 72 Exp[2 Pi I 4/60] + 180 Exp[2 Pi I 5/60] + 72 Exp[2 Pi I 6/60] + -216 Exp[2 Pi I 7/60] + -72 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 10/60] + 216 Exp[2 Pi I 13/60] + -72 Exp[2 Pi I 14/60] + -180 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-112 + 64 Exp[2 Pi I/60] + 80 Exp[2 Pi I 2/60] + 80 Exp[2 Pi I 4/60] + -24 Exp[2 Pi I 5/60] + 80 Exp[2 Pi I 6/60] + -32 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 9/60] + 16 Exp[2 Pi I 10/60] + -64 Exp[2 Pi I 11/60] + 32 Exp[2 Pi I 13/60] + -80 Exp[2 Pi I 14/60] + 40 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (36 + -4 Exp[2 Pi I 2/60] + -4 Exp[2 Pi I 4/60] + 57 Exp[2 Pi I 5/60] + -4 Exp[2 Pi I 6/60] + 4 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 10/60] + 4 Exp[2 Pi I 14/60] + -57 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 11 Exp[2 Pi I/4], "m" -> -5|>,
                <|
                  "e" -> (72 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 5/20] + 72 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (24 Exp[2 Pi I 3/20] + -162 Exp[2 Pi I 5/20] + 24 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-24 Exp[2 Pi I 3/20] + 162 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-72 Exp[2 Pi I 3/20] + -9 Exp[2 Pi I 5/20] + -72 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> -11 Exp[2 Pi I/4], "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + -8 Exp[2 Pi I 2/5] + -8 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> 45, "m" -> -3|>,
                <|"e" -> (-30 + 120 Exp[2 Pi I 2/5] + 120 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (-30 + 120 Exp[2 Pi I 2/5] + 120 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> 45, "m" -> 3|>,
                <|"e" -> (1 + -8 Exp[2 Pi I 2/5] + -8 Exp[2 Pi I 3/5]), "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-24 Exp[2 Pi I 3/20] + 12 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|"e" -> -18 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (-24 Exp[2 Pi I 3/20] + 12 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> 4|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -5|>,
                <|
                  "e" -> (8 Exp[2 Pi I 3/20] + 11 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (56 Exp[2 Pi I 3/20] + 42 Exp[2 Pi I 5/20] + 56 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-56 Exp[2 Pi I 3/20] + -42 Exp[2 Pi I 5/20] + -56 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-8 Exp[2 Pi I 3/20] + -11 Exp[2 Pi I 5/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -5|>,
                <|"e" -> (19 + 8 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> (-98 + -56 Exp[2 Pi I 2/5] + -56 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (-98 + -56 Exp[2 Pi I 2/5] + -56 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> (19 + 8 Exp[2 Pi I 2/5] + 8 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> -1, "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (8 Exp[2 Pi I 3/20] + -4 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|"e" -> 14 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (8 Exp[2 Pi I 3/20] + -4 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> 4|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-2 + -2 Exp[2 Pi I/60] + Exp[2 Pi I 2/60] + 6 Exp[2 Pi I 5/60] + 2 Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 8/60] + 2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 11/60] + -2 Exp[2 Pi I 13/60] + -2 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-16 + -8 Exp[2 Pi I 2/60] + 16 Exp[2 Pi I 4/60] + 2 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 6/60] + 8 Exp[2 Pi I 8/60] + -16 Exp[2 Pi I 14/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-18 + -6 Exp[2 Pi I/60] + -3 Exp[2 Pi I 2/60] + -30 Exp[2 Pi I 5/60] + 6 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 8/60] + 6 Exp[2 Pi I 9/60] + 18 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 11/60] + -6 Exp[2 Pi I 13/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-64 + -16 Exp[2 Pi I/60] + -48 Exp[2 Pi I 2/60] + 96 Exp[2 Pi I 4/60] + 8 Exp[2 Pi I 5/60] + 96 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 7/60] + 48 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 9/60] + 32 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + -96 Exp[2 Pi I 14/60] + -16 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-28 + 28 Exp[2 Pi I/60] + -14 Exp[2 Pi I 2/60] + 28 Exp[2 Pi I 5/60] + -28 Exp[2 Pi I 7/60] + 14 Exp[2 Pi I 8/60] + -28 Exp[2 Pi I 9/60] + 28 Exp[2 Pi I 10/60] + -28 Exp[2 Pi I 11/60] + 28 Exp[2 Pi I 13/60] + 28 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> -84 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (-28 + -28 Exp[2 Pi I/60] + -14 Exp[2 Pi I 2/60] + -28 Exp[2 Pi I 5/60] + 28 Exp[2 Pi I 7/60] + 14 Exp[2 Pi I 8/60] + 28 Exp[2 Pi I 9/60] + 28 Exp[2 Pi I 10/60] + 28 Exp[2 Pi I 11/60] + -28 Exp[2 Pi I 13/60] + -28 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (64 + -16 Exp[2 Pi I/60] + 48 Exp[2 Pi I 2/60] + -96 Exp[2 Pi I 4/60] + 8 Exp[2 Pi I 5/60] + -96 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 7/60] + -48 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 9/60] + -32 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + 96 Exp[2 Pi I 14/60] + -16 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-18 + 6 Exp[2 Pi I/60] + -3 Exp[2 Pi I 2/60] + 30 Exp[2 Pi I 5/60] + -6 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 8/60] + -6 Exp[2 Pi I 9/60] + 18 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 11/60] + 6 Exp[2 Pi I 13/60] + 6 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (16 + 8 Exp[2 Pi I 2/60] + -16 Exp[2 Pi I 4/60] + 2 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 6/60] + -8 Exp[2 Pi I 8/60] + 16 Exp[2 Pi I 14/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-2 + 2 Exp[2 Pi I/60] + Exp[2 Pi I 2/60] + -6 Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 8/60] + -2 Exp[2 Pi I 9/60] + 2 Exp[2 Pi I 10/60] + -2 Exp[2 Pi I 11/60] + 2 Exp[2 Pi I 13/60] + 2 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-15 Exp[2 Pi I/12] + 15 Exp[2 Pi I 3/12]), "m" -> -5|>,
                <|
                  "e" -> (6 + -128 Exp[2 Pi I/60] + 6 Exp[2 Pi I 2/60] + -6 Exp[2 Pi I 4/60] + 72 Exp[2 Pi I 5/60] + -6 Exp[2 Pi I 6/60] + 64 Exp[2 Pi I 7/60] + -6 Exp[2 Pi I 8/60] + 128 Exp[2 Pi I 9/60] + -18 Exp[2 Pi I 10/60] + 128 Exp[2 Pi I 11/60] + -64 Exp[2 Pi I 13/60] + 6 Exp[2 Pi I 14/60] + -56 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-171 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 7/60] + 72 Exp[2 Pi I 13/60] + 171 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (120 + 192 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + -120 Exp[2 Pi I 4/60] + -48 Exp[2 Pi I 5/60] + -120 Exp[2 Pi I 6/60] + -96 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + -192 Exp[2 Pi I 9/60] + -120 Exp[2 Pi I 10/60] + -192 Exp[2 Pi I 11/60] + 96 Exp[2 Pi I 13/60] + 120 Exp[2 Pi I 14/60] + 144 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-294 Exp[2 Pi I 5/60] + -168 Exp[2 Pi I 7/60] + 168 Exp[2 Pi I 13/60] + 294 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (504 + 252 Exp[2 Pi I/15] + 252 Exp[2 Pi I 4/15] + 504 Exp[2 Pi I 5/15]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-294 Exp[2 Pi I 5/60] + -168 Exp[2 Pi I 7/60] + 168 Exp[2 Pi I 13/60] + 294 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (120 + -192 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + -120 Exp[2 Pi I 4/60] + 48 Exp[2 Pi I 5/60] + -120 Exp[2 Pi I 6/60] + 96 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + 192 Exp[2 Pi I 9/60] + -120 Exp[2 Pi I 10/60] + 192 Exp[2 Pi I 11/60] + -96 Exp[2 Pi I 13/60] + 120 Exp[2 Pi I 14/60] + -144 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-171 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 7/60] + 72 Exp[2 Pi I 13/60] + 171 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (6 + 128 Exp[2 Pi I/60] + 6 Exp[2 Pi I 2/60] + -6 Exp[2 Pi I 4/60] + -72 Exp[2 Pi I 5/60] + -6 Exp[2 Pi I 6/60] + -64 Exp[2 Pi I 7/60] + -6 Exp[2 Pi I 8/60] + -128 Exp[2 Pi I 9/60] + -18 Exp[2 Pi I 10/60] + -128 Exp[2 Pi I 11/60] + 64 Exp[2 Pi I 13/60] + 6 Exp[2 Pi I 14/60] + 56 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|"e" -> (-15 Exp[2 Pi I/12] + 15 Exp[2 Pi I 3/12]), "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-2 + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + -2 Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 6/20] + -1 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|"e" -> 2 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-18 + -3 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 4/20] + 18 Exp[2 Pi I 5/20] + 3 Exp[2 Pi I 6/20] + -3 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (16 Exp[2 Pi I 3/20] + -8 Exp[2 Pi I 5/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-28 + 14 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20] + -28 Exp[2 Pi I 5/20] + 14 Exp[2 Pi I 6/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -84 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (-28 + -14 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20] + 28 Exp[2 Pi I 5/20] + 14 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (16 Exp[2 Pi I 3/20] + -8 Exp[2 Pi I 5/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-18 + 3 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 4/20] + -18 Exp[2 Pi I 5/20] + 3 Exp[2 Pi I 6/20] + 3 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 2 Exp[2 Pi I/4], "m" -> 4|>,
                <|
                  "e" -> (-2 + Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 6/20] + Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -15 Exp[2 Pi I/12], "m" -> -5|>,
                <|
                  "e" -> (18 + 64 Exp[2 Pi I/60] + 6 Exp[2 Pi I 2/60] + 72 Exp[2 Pi I 5/60] + 64 Exp[2 Pi I 7/60] + -6 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 9/60] + -18 Exp[2 Pi I 10/60] + -64 Exp[2 Pi I 11/60] + -64 Exp[2 Pi I 13/60] + -80 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (72 Exp[2 Pi I/60] + -171 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 7/60] + -72 Exp[2 Pi I 9/60] + -72 Exp[2 Pi I 11/60] + 72 Exp[2 Pi I 13/60] + 72 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (120 + -96 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + -48 Exp[2 Pi I 5/60] + -96 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + 96 Exp[2 Pi I 9/60] + -120 Exp[2 Pi I 10/60] + 96 Exp[2 Pi I 11/60] + 96 Exp[2 Pi I 13/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (168 Exp[2 Pi I/60] + -294 Exp[2 Pi I 5/60] + -168 Exp[2 Pi I 7/60] + -168 Exp[2 Pi I 9/60] + -168 Exp[2 Pi I 11/60] + 168 Exp[2 Pi I 13/60] + 168 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-252 + 252 Exp[2 Pi I/15] + 252 Exp[2 Pi I 2/15] + -252 Exp[2 Pi I 3/15] + 252 Exp[2 Pi I 4/15] + 504 Exp[2 Pi I 5/15] + 252 Exp[2 Pi I 7/15]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (168 Exp[2 Pi I/60] + -294 Exp[2 Pi I 5/60] + -168 Exp[2 Pi I 7/60] + -168 Exp[2 Pi I 9/60] + -168 Exp[2 Pi I 11/60] + 168 Exp[2 Pi I 13/60] + 168 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (120 + 96 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + 48 Exp[2 Pi I 5/60] + 96 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + -96 Exp[2 Pi I 9/60] + -120 Exp[2 Pi I 10/60] + -96 Exp[2 Pi I 11/60] + -96 Exp[2 Pi I 13/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (72 Exp[2 Pi I/60] + -171 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 7/60] + -72 Exp[2 Pi I 9/60] + -72 Exp[2 Pi I 11/60] + 72 Exp[2 Pi I 13/60] + 72 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (18 + -64 Exp[2 Pi I/60] + 6 Exp[2 Pi I 2/60] + -72 Exp[2 Pi I 5/60] + -64 Exp[2 Pi I 7/60] + -6 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 9/60] + -18 Exp[2 Pi I 10/60] + 64 Exp[2 Pi I 11/60] + 64 Exp[2 Pi I 13/60] + 80 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|"e" -> -15 Exp[2 Pi I/12], "m" -> 5|>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-1 + -1 Exp[2 Pi I 2/60] + Exp[2 Pi I 4/60] + -6 Exp[2 Pi I 5/60] + Exp[2 Pi I 6/60] + -2 Exp[2 Pi I 7/60] + Exp[2 Pi I 8/60] + -2 Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 13/60] + -1 Exp[2 Pi I 14/60] + 6 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-8 + 8 Exp[2 Pi I 2/60] + 8 Exp[2 Pi I 4/60] + -2 Exp[2 Pi I 5/60] + 8 Exp[2 Pi I 6/60] + -8 Exp[2 Pi I 8/60] + -8 Exp[2 Pi I 14/60] + 2 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (3 + 3 Exp[2 Pi I 2/60] + -3 Exp[2 Pi I 4/60] + 30 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 6/60] + -6 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 8/60] + -18 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 14/60] + -30 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (16 + 48 Exp[2 Pi I 2/60] + 48 Exp[2 Pi I 4/60] + -8 Exp[2 Pi I 5/60] + 48 Exp[2 Pi I 6/60] + -16 Exp[2 Pi I 7/60] + -48 Exp[2 Pi I 8/60] + -32 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 13/60] + -48 Exp[2 Pi I 14/60] + 8 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (14 + 14 Exp[2 Pi I 2/60] + -14 Exp[2 Pi I 4/60] + -28 Exp[2 Pi I 5/60] + -14 Exp[2 Pi I 6/60] + 28 Exp[2 Pi I 7/60] + -14 Exp[2 Pi I 8/60] + -28 Exp[2 Pi I 10/60] + -28 Exp[2 Pi I 13/60] + 14 Exp[2 Pi I 14/60] + 28 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (84 Exp[2 Pi I/12] + -84 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|
                  "e" -> (14 + 14 Exp[2 Pi I 2/60] + -14 Exp[2 Pi I 4/60] + 28 Exp[2 Pi I 5/60] + -14 Exp[2 Pi I 6/60] + -28 Exp[2 Pi I 7/60] + -14 Exp[2 Pi I 8/60] + -28 Exp[2 Pi I 10/60] + 28 Exp[2 Pi I 13/60] + 14 Exp[2 Pi I 14/60] + -28 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-16 + -48 Exp[2 Pi I 2/60] + -48 Exp[2 Pi I 4/60] + -8 Exp[2 Pi I 5/60] + -48 Exp[2 Pi I 6/60] + -16 Exp[2 Pi I 7/60] + 48 Exp[2 Pi I 8/60] + 32 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 13/60] + 48 Exp[2 Pi I 14/60] + 8 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (3 + 3 Exp[2 Pi I 2/60] + -3 Exp[2 Pi I 4/60] + -30 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 8/60] + -18 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 14/60] + 30 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (8 + -8 Exp[2 Pi I 2/60] + -8 Exp[2 Pi I 4/60] + -2 Exp[2 Pi I 5/60] + -8 Exp[2 Pi I 6/60] + 8 Exp[2 Pi I 8/60] + 8 Exp[2 Pi I 14/60] + 2 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-1 + -1 Exp[2 Pi I 2/60] + Exp[2 Pi I 4/60] + 6 Exp[2 Pi I 5/60] + Exp[2 Pi I 6/60] + 2 Exp[2 Pi I 7/60] + Exp[2 Pi I 8/60] + -2 Exp[2 Pi I 10/60] + -2 Exp[2 Pi I 13/60] + -1 Exp[2 Pi I 14/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -6|>,
                <|"e" -> (-22 + -44 Exp[2 Pi I 2/5] + -44 Exp[2 Pi I 3/5]), "m" -> -4|>,
                <|"e" -> -165, "m" -> -2|>,
                <|"e" -> (44 + 88 Exp[2 Pi I 2/5] + 88 Exp[2 Pi I 3/5]), "m" -> 0|>,
                <|"e" -> -165, "m" -> 2|>,
                <|"e" -> (-22 + -44 Exp[2 Pi I 2/5] + -44 Exp[2 Pi I 3/5]), "m" -> 4|>,
                <|"e" -> 5, "m" -> 6|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (4 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (44 Exp[2 Pi I 3/20] + -77 Exp[2 Pi I 5/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> -66 Exp[2 Pi I/4], "m" -> -1|>,
                <|"e" -> -66 Exp[2 Pi I/4], "m" -> 1|>,
                <|
                  "e" -> (44 Exp[2 Pi I 3/20] + -77 Exp[2 Pi I 5/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (4 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (3 + 4 Exp[2 Pi I 2/5] + 4 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> (33 + -44 Exp[2 Pi I 2/5] + -44 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> -66, "m" -> -1|>,
                <|"e" -> 66, "m" -> 1|>,
                <|"e" -> (-33 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> (-3 + -4 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]), "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-88 Exp[2 Pi I 3/20] + 44 Exp[2 Pi I 5/20] + -88 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|"e" -> 165 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> -165 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (88 Exp[2 Pi I 3/20] + -44 Exp[2 Pi I 5/20] + 88 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|"e" -> 15 Exp[2 Pi I/4], "m" -> 6|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (10 + -5 Exp[2 Pi I 2/20] + -20 Exp[2 Pi I 3/20] + 10 Exp[2 Pi I 4/20] + 20 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-60 + -84 Exp[2 Pi I/20] + 60 Exp[2 Pi I 2/20] + -12 Exp[2 Pi I 3/20] + -60 Exp[2 Pi I 4/20] + -72 Exp[2 Pi I 5/20] + 36 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (48 Exp[2 Pi I/20] + -210 Exp[2 Pi I 2/20] + -96 Exp[2 Pi I 3/20] + 144 Exp[2 Pi I 5/20] + -72 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-20 + -100 Exp[2 Pi I/20] + -140 Exp[2 Pi I 2/20] + -60 Exp[2 Pi I 3/20] + -20 Exp[2 Pi I 4/20] + -40 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-330 + 165 Exp[2 Pi I 2/20] + -420 Exp[2 Pi I 3/20] + -330 Exp[2 Pi I 4/20] + 420 Exp[2 Pi I 5/20] + -210 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-600 + -456 Exp[2 Pi I/20] + 120 Exp[2 Pi I 2/20] + 72 Exp[2 Pi I 3/20] + -600 Exp[2 Pi I 4/20] + -528 Exp[2 Pi I 5/20] + 264 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -420 Exp[2 Pi I 3/5], "m" -> 0|>,
                <|
                  "e" -> (600 + -456 Exp[2 Pi I/20] + -120 Exp[2 Pi I 2/20] + 72 Exp[2 Pi I 3/20] + 600 Exp[2 Pi I 4/20] + -528 Exp[2 Pi I 5/20] + 264 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-330 + 165 Exp[2 Pi I 2/20] + 420 Exp[2 Pi I 3/20] + -330 Exp[2 Pi I 4/20] + -420 Exp[2 Pi I 5/20] + 210 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (20 + -100 Exp[2 Pi I/20] + 140 Exp[2 Pi I 2/20] + -60 Exp[2 Pi I 3/20] + 20 Exp[2 Pi I 4/20] + -40 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-48 Exp[2 Pi I/20] + -210 Exp[2 Pi I 2/20] + 96 Exp[2 Pi I 3/20] + -144 Exp[2 Pi I 5/20] + 72 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (60 + -84 Exp[2 Pi I/20] + -60 Exp[2 Pi I 2/20] + -12 Exp[2 Pi I 3/20] + 60 Exp[2 Pi I 4/20] + -72 Exp[2 Pi I 5/20] + 36 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (10 + -5 Exp[2 Pi I 2/20] + 20 Exp[2 Pi I 3/20] + 10 Exp[2 Pi I 4/20] + -20 Exp[2 Pi I 5/20] + 10 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + 10 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (12 Exp[2 Pi I/20] + -60 Exp[2 Pi I 2/20] + -24 Exp[2 Pi I 3/20] + 60 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + -60 Exp[2 Pi I 6/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-24 Exp[2 Pi I/20] + -72 Exp[2 Pi I 3/20] + 210 Exp[2 Pi I 4/20] + -72 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-100 Exp[2 Pi I/20] + -20 Exp[2 Pi I 2/20] + 40 Exp[2 Pi I 3/20] + -140 Exp[2 Pi I 4/20] + 40 Exp[2 Pi I 5/20] + -20 Exp[2 Pi I 6/20] + -100 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (210 Exp[2 Pi I/20] + 330 Exp[2 Pi I 2/20] + 210 Exp[2 Pi I 3/20] + -165 Exp[2 Pi I 4/20] + 210 Exp[2 Pi I 5/20] + 330 Exp[2 Pi I 6/20] + 210 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (408 Exp[2 Pi I/20] + -600 Exp[2 Pi I 2/20] + -336 Exp[2 Pi I 3/20] + 120 Exp[2 Pi I 4/20] + -336 Exp[2 Pi I 5/20] + -600 Exp[2 Pi I 6/20] + 408 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -420 Exp[2 Pi I/5], "m" -> 0|>,
                <|
                  "e" -> (408 Exp[2 Pi I/20] + 600 Exp[2 Pi I 2/20] + -336 Exp[2 Pi I 3/20] + -120 Exp[2 Pi I 4/20] + -336 Exp[2 Pi I 5/20] + 600 Exp[2 Pi I 6/20] + 408 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-210 Exp[2 Pi I/20] + 330 Exp[2 Pi I 2/20] + -210 Exp[2 Pi I 3/20] + -165 Exp[2 Pi I 4/20] + -210 Exp[2 Pi I 5/20] + 330 Exp[2 Pi I 6/20] + -210 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-100 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + 40 Exp[2 Pi I 3/20] + 140 Exp[2 Pi I 4/20] + 40 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 6/20] + -100 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (24 Exp[2 Pi I/20] + 72 Exp[2 Pi I 3/20] + 210 Exp[2 Pi I 4/20] + 72 Exp[2 Pi I 5/20] + 24 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (12 Exp[2 Pi I/20] + 60 Exp[2 Pi I 2/20] + -24 Exp[2 Pi I 3/20] + -60 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + 60 Exp[2 Pi I 6/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-10 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + -10 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + -10 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-10 + -10 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + 20 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 6/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-60 + -12 Exp[2 Pi I/20] + 60 Exp[2 Pi I 2/20] + 24 Exp[2 Pi I 3/20] + -36 Exp[2 Pi I 5/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (24 Exp[2 Pi I/20] + -48 Exp[2 Pi I 3/20] + -48 Exp[2 Pi I 5/20] + -210 Exp[2 Pi I 6/20] + -96 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-20 + 100 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + -200 Exp[2 Pi I 3/20] + 140 Exp[2 Pi I 5/20] + 160 Exp[2 Pi I 6/20] + -60 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (330 + -210 Exp[2 Pi I/20] + -330 Exp[2 Pi I 2/20] + 420 Exp[2 Pi I 3/20] + -165 Exp[2 Pi I 6/20] + 420 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-600 + -408 Exp[2 Pi I/20] + 600 Exp[2 Pi I 2/20] + 816 Exp[2 Pi I 3/20] + -744 Exp[2 Pi I 5/20] + 480 Exp[2 Pi I 6/20] + 72 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (420 + 420 Exp[2 Pi I/5] + 420 Exp[2 Pi I 2/5] + 420 Exp[2 Pi I 3/5]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (600 + -408 Exp[2 Pi I/20] + -600 Exp[2 Pi I 2/20] + 816 Exp[2 Pi I 3/20] + -744 Exp[2 Pi I 5/20] + -480 Exp[2 Pi I 6/20] + 72 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (330 + 210 Exp[2 Pi I/20] + -330 Exp[2 Pi I 2/20] + -420 Exp[2 Pi I 3/20] + -165 Exp[2 Pi I 6/20] + -420 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (20 + 100 Exp[2 Pi I/20] + -20 Exp[2 Pi I 2/20] + -200 Exp[2 Pi I 3/20] + 140 Exp[2 Pi I 5/20] + -160 Exp[2 Pi I 6/20] + -60 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-24 Exp[2 Pi I/20] + 48 Exp[2 Pi I 3/20] + 48 Exp[2 Pi I 5/20] + -210 Exp[2 Pi I 6/20] + 96 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (60 + -12 Exp[2 Pi I/20] + -60 Exp[2 Pi I 2/20] + 24 Exp[2 Pi I 3/20] + -36 Exp[2 Pi I 5/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-10 + 10 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -20 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 6/20] + -20 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (5 + 5 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + 20 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + -20 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (84 Exp[2 Pi I/20] + -60 Exp[2 Pi I 2/20] + -48 Exp[2 Pi I 3/20] + 60 Exp[2 Pi I 4/20] + 12 Exp[2 Pi I 5/20] + -96 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-210 + -48 Exp[2 Pi I/20] + 210 Exp[2 Pi I 2/20] + -24 Exp[2 Pi I 3/20] + -210 Exp[2 Pi I 4/20] + 96 Exp[2 Pi I 5/20] + 210 Exp[2 Pi I 6/20] + -48 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-160 + 100 Exp[2 Pi I/20] + 140 Exp[2 Pi I 2/20] + -80 Exp[2 Pi I 3/20] + -140 Exp[2 Pi I 4/20] + 60 Exp[2 Pi I 5/20] + 160 Exp[2 Pi I 6/20] + -160 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-165 + -165 Exp[2 Pi I 2/20] + -210 Exp[2 Pi I 3/20] + 165 Exp[2 Pi I 4/20] + 420 Exp[2 Pi I 5/20] + 165 Exp[2 Pi I 6/20] + -420 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-480 + 456 Exp[2 Pi I/20] + -120 Exp[2 Pi I 2/20] + -192 Exp[2 Pi I 3/20] + 120 Exp[2 Pi I 4/20] + -72 Exp[2 Pi I 5/20] + 480 Exp[2 Pi I 6/20] + -384 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -420 Exp[2 Pi I 2/5], "m" -> 0|>,
                <|
                  "e" -> (480 + 456 Exp[2 Pi I/20] + 120 Exp[2 Pi I 2/20] + -192 Exp[2 Pi I 3/20] + -120 Exp[2 Pi I 4/20] + -72 Exp[2 Pi I 5/20] + -480 Exp[2 Pi I 6/20] + -384 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-165 + -165 Exp[2 Pi I 2/20] + 210 Exp[2 Pi I 3/20] + 165 Exp[2 Pi I 4/20] + -420 Exp[2 Pi I 5/20] + 165 Exp[2 Pi I 6/20] + 420 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (160 + 100 Exp[2 Pi I/20] + -140 Exp[2 Pi I 2/20] + -80 Exp[2 Pi I 3/20] + 140 Exp[2 Pi I 4/20] + 60 Exp[2 Pi I 5/20] + -160 Exp[2 Pi I 6/20] + -160 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-210 + 48 Exp[2 Pi I/20] + 210 Exp[2 Pi I 2/20] + 24 Exp[2 Pi I 3/20] + -210 Exp[2 Pi I 4/20] + -96 Exp[2 Pi I 5/20] + 210 Exp[2 Pi I 6/20] + 48 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (84 Exp[2 Pi I/20] + 60 Exp[2 Pi I 2/20] + -48 Exp[2 Pi I 3/20] + -60 Exp[2 Pi I 4/20] + 12 Exp[2 Pi I 5/20] + -96 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (5 + 5 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + -20 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-3 + 18 Exp[2 Pi I/60] + -1 Exp[2 Pi I 2/60] + 2 Exp[2 Pi I 4/60] + 15 Exp[2 Pi I 5/60] + 2 Exp[2 Pi I 6/60] + -18 Exp[2 Pi I 7/60] + Exp[2 Pi I 8/60] + -18 Exp[2 Pi I 9/60] + -1 Exp[2 Pi I 10/60] + -18 Exp[2 Pi I 11/60] + 18 Exp[2 Pi I 13/60] + -2 Exp[2 Pi I 14/60] + 18 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-96 + -36 Exp[2 Pi I 2/60] + 72 Exp[2 Pi I 4/60] + -6 Exp[2 Pi I 5/60] + 72 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -24 Exp[2 Pi I 10/60] + -72 Exp[2 Pi I 14/60] + 12 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-84 + -36 Exp[2 Pi I 2/60] + 72 Exp[2 Pi I 4/60] + -18 Exp[2 Pi I 5/60] + 72 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -12 Exp[2 Pi I 10/60] + -72 Exp[2 Pi I 14/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (80 Exp[2 Pi I/60] + -20 Exp[2 Pi I 2/60] + 40 Exp[2 Pi I 4/60] + -50 Exp[2 Pi I 5/60] + 40 Exp[2 Pi I 6/60] + 80 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + -80 Exp[2 Pi I 9/60] + 40 Exp[2 Pi I 10/60] + -80 Exp[2 Pi I 11/60] + -80 Exp[2 Pi I 13/60] + -40 Exp[2 Pi I 14/60] + 180 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (225 + 270 Exp[2 Pi I/60] + 75 Exp[2 Pi I 2/60] + -150 Exp[2 Pi I 4/60] + 225 Exp[2 Pi I 5/60] + -150 Exp[2 Pi I 6/60] + -270 Exp[2 Pi I 7/60] + -75 Exp[2 Pi I 8/60] + -270 Exp[2 Pi I 9/60] + 75 Exp[2 Pi I 10/60] + -270 Exp[2 Pi I 11/60] + 270 Exp[2 Pi I 13/60] + 150 Exp[2 Pi I 14/60] + 270 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (288 + 48 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + -240 Exp[2 Pi I 4/60] + -12 Exp[2 Pi I 5/60] + -240 Exp[2 Pi I 6/60] + 48 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + -48 Exp[2 Pi I 9/60] + 48 Exp[2 Pi I 10/60] + -48 Exp[2 Pi I 11/60] + -48 Exp[2 Pi I 13/60] + 240 Exp[2 Pi I 14/60] + 72 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> -252 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (288 + -48 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + -240 Exp[2 Pi I 4/60] + 12 Exp[2 Pi I 5/60] + -240 Exp[2 Pi I 6/60] + -48 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + 48 Exp[2 Pi I 9/60] + 48 Exp[2 Pi I 10/60] + 48 Exp[2 Pi I 11/60] + 48 Exp[2 Pi I 13/60] + 240 Exp[2 Pi I 14/60] + -72 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-225 + 270 Exp[2 Pi I/60] + -75 Exp[2 Pi I 2/60] + 150 Exp[2 Pi I 4/60] + 225 Exp[2 Pi I 5/60] + 150 Exp[2 Pi I 6/60] + -270 Exp[2 Pi I 7/60] + 75 Exp[2 Pi I 8/60] + -270 Exp[2 Pi I 9/60] + -75 Exp[2 Pi I 10/60] + -270 Exp[2 Pi I 11/60] + 270 Exp[2 Pi I 13/60] + -150 Exp[2 Pi I 14/60] + 270 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-80 Exp[2 Pi I/60] + -20 Exp[2 Pi I 2/60] + 40 Exp[2 Pi I 4/60] + 50 Exp[2 Pi I 5/60] + 40 Exp[2 Pi I 6/60] + -80 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + 80 Exp[2 Pi I 9/60] + 40 Exp[2 Pi I 10/60] + 80 Exp[2 Pi I 11/60] + 80 Exp[2 Pi I 13/60] + -40 Exp[2 Pi I 14/60] + -180 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (84 + 36 Exp[2 Pi I 2/60] + -72 Exp[2 Pi I 4/60] + -18 Exp[2 Pi I 5/60] + -72 Exp[2 Pi I 6/60] + -36 Exp[2 Pi I 8/60] + 12 Exp[2 Pi I 10/60] + 72 Exp[2 Pi I 14/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-96 + -36 Exp[2 Pi I 2/60] + 72 Exp[2 Pi I 4/60] + 6 Exp[2 Pi I 5/60] + 72 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -24 Exp[2 Pi I 10/60] + -72 Exp[2 Pi I 14/60] + -12 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (3 + 18 Exp[2 Pi I/60] + Exp[2 Pi I 2/60] + -2 Exp[2 Pi I 4/60] + 15 Exp[2 Pi I 5/60] + -2 Exp[2 Pi I 6/60] + -18 Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 8/60] + -18 Exp[2 Pi I 9/60] + Exp[2 Pi I 10/60] + -18 Exp[2 Pi I 11/60] + 18 Exp[2 Pi I 13/60] + 2 Exp[2 Pi I 14/60] + 18 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (1 + Exp[2 Pi I 2/60] + -1 Exp[2 Pi I 4/60] + -1 Exp[2 Pi I 5/60] + -1 Exp[2 Pi I 6/60] + -1 Exp[2 Pi I 8/60] + Exp[2 Pi I 10/60] + Exp[2 Pi I 14/60] + -1 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|"e" -> (-6 Exp[2 Pi I/12] + 6 Exp[2 Pi I 3/12]), "m" -> -5|>,
                <|
                  "e" -> (36 + -24 Exp[2 Pi I/60] + 36 Exp[2 Pi I 2/60] + -36 Exp[2 Pi I 4/60] + -10 Exp[2 Pi I 5/60] + -36 Exp[2 Pi I 6/60] + 12 Exp[2 Pi I 7/60] + -36 Exp[2 Pi I 8/60] + 24 Exp[2 Pi I 9/60] + 12 Exp[2 Pi I 10/60] + 24 Exp[2 Pi I 11/60] + -12 Exp[2 Pi I 13/60] + 36 Exp[2 Pi I 14/60] + -34 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-50 Exp[2 Pi I 5/60] + 80 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 13/60] + 50 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-75 + -75 Exp[2 Pi I 2/60] + 75 Exp[2 Pi I 4/60] + -15 Exp[2 Pi I 5/60] + 75 Exp[2 Pi I 6/60] + 75 Exp[2 Pi I 8/60] + -75 Exp[2 Pi I 10/60] + -75 Exp[2 Pi I 14/60] + -15 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-12 Exp[2 Pi I 5/60] + 48 Exp[2 Pi I 7/60] + -48 Exp[2 Pi I 13/60] + 12 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-336 Exp[2 Pi I/60] + -140 Exp[2 Pi I 5/60] + 168 Exp[2 Pi I 7/60] + 336 Exp[2 Pi I 9/60] + 336 Exp[2 Pi I 11/60] + -168 Exp[2 Pi I 13/60] + -476 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (12 Exp[2 Pi I 5/60] + -48 Exp[2 Pi I 7/60] + 48 Exp[2 Pi I 13/60] + -12 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (75 + 75 Exp[2 Pi I 2/60] + -75 Exp[2 Pi I 4/60] + -15 Exp[2 Pi I 5/60] + -75 Exp[2 Pi I 6/60] + -75 Exp[2 Pi I 8/60] + 75 Exp[2 Pi I 10/60] + 75 Exp[2 Pi I 14/60] + -15 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (50 Exp[2 Pi I 5/60] + -80 Exp[2 Pi I 7/60] + 80 Exp[2 Pi I 13/60] + -50 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-36 + -24 Exp[2 Pi I/60] + -36 Exp[2 Pi I 2/60] + 36 Exp[2 Pi I 4/60] + -10 Exp[2 Pi I 5/60] + 36 Exp[2 Pi I 6/60] + 12 Exp[2 Pi I 7/60] + 36 Exp[2 Pi I 8/60] + 24 Exp[2 Pi I 9/60] + -12 Exp[2 Pi I 10/60] + 24 Exp[2 Pi I 11/60] + -12 Exp[2 Pi I 13/60] + -36 Exp[2 Pi I 14/60] + -34 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|"e" -> (6 Exp[2 Pi I/12] + -6 Exp[2 Pi I 3/12]), "m" -> 5|>,
                <|
                  "e" -> (-1 + -1 Exp[2 Pi I 2/60] + Exp[2 Pi I 4/60] + -1 Exp[2 Pi I 5/60] + Exp[2 Pi I 6/60] + Exp[2 Pi I 8/60] + -1 Exp[2 Pi I 10/60] + -1 Exp[2 Pi I 14/60] + -1 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-12 + -6 Exp[2 Pi I 3/20] + -6 Exp[2 Pi I 4/20] + 12 Exp[2 Pi I 5/20] + 6 Exp[2 Pi I 6/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (24 Exp[2 Pi I 3/20] + -12 Exp[2 Pi I 5/20] + 24 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-20 + -30 Exp[2 Pi I 3/20] + 30 Exp[2 Pi I 4/20] + -20 Exp[2 Pi I 5/20] + -30 Exp[2 Pi I 6/20] + -30 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> 75 Exp[2 Pi I/4], "m" -> -2|>,
                <|
                  "e" -> (24 + 36 Exp[2 Pi I 3/20] + 36 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + -36 Exp[2 Pi I 6/20] + 36 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-24 + 36 Exp[2 Pi I 3/20] + -36 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + 36 Exp[2 Pi I 6/20] + 36 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -75 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (20 + -30 Exp[2 Pi I 3/20] + -30 Exp[2 Pi I 4/20] + -20 Exp[2 Pi I 5/20] + 30 Exp[2 Pi I 6/20] + -30 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-24 Exp[2 Pi I 3/20] + 12 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (12 + -6 Exp[2 Pi I 3/20] + 6 Exp[2 Pi I 4/20] + 12 Exp[2 Pi I 5/20] + -6 Exp[2 Pi I 6/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 6|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-1 + Exp[2 Pi I 2/60] + -1 Exp[2 Pi I 5/60] + -1 Exp[2 Pi I 8/60] + Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|"e" -> -6 Exp[2 Pi I/12], "m" -> -5|>,
                <|
                  "e" -> (-12 + 12 Exp[2 Pi I/60] + 36 Exp[2 Pi I 2/60] + -10 Exp[2 Pi I 5/60] + 12 Exp[2 Pi I 7/60] + -36 Exp[2 Pi I 8/60] + -12 Exp[2 Pi I 9/60] + 12 Exp[2 Pi I 10/60] + -12 Exp[2 Pi I 11/60] + -12 Exp[2 Pi I 13/60] + 32 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-80 Exp[2 Pi I/60] + -50 Exp[2 Pi I 5/60] + 80 Exp[2 Pi I 7/60] + 80 Exp[2 Pi I 9/60] + 80 Exp[2 Pi I 11/60] + -80 Exp[2 Pi I 13/60] + -80 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (75 + -75 Exp[2 Pi I 2/60] + -15 Exp[2 Pi I 5/60] + 75 Exp[2 Pi I 8/60] + -75 Exp[2 Pi I 10/60] + 30 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-48 Exp[2 Pi I/60] + -12 Exp[2 Pi I 5/60] + 48 Exp[2 Pi I 7/60] + 48 Exp[2 Pi I 9/60] + 48 Exp[2 Pi I 11/60] + -48 Exp[2 Pi I 13/60] + -48 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (168 Exp[2 Pi I/60] + -140 Exp[2 Pi I 5/60] + 168 Exp[2 Pi I 7/60] + -168 Exp[2 Pi I 9/60] + -168 Exp[2 Pi I 11/60] + -168 Exp[2 Pi I 13/60] + 448 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (48 Exp[2 Pi I/60] + 12 Exp[2 Pi I 5/60] + -48 Exp[2 Pi I 7/60] + -48 Exp[2 Pi I 9/60] + -48 Exp[2 Pi I 11/60] + 48 Exp[2 Pi I 13/60] + 48 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-75 + 75 Exp[2 Pi I 2/60] + -15 Exp[2 Pi I 5/60] + -75 Exp[2 Pi I 8/60] + 75 Exp[2 Pi I 10/60] + 30 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (80 Exp[2 Pi I/60] + 50 Exp[2 Pi I 5/60] + -80 Exp[2 Pi I 7/60] + -80 Exp[2 Pi I 9/60] + -80 Exp[2 Pi I 11/60] + 80 Exp[2 Pi I 13/60] + 80 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (12 + 12 Exp[2 Pi I/60] + -36 Exp[2 Pi I 2/60] + -10 Exp[2 Pi I 5/60] + 12 Exp[2 Pi I 7/60] + 36 Exp[2 Pi I 8/60] + -12 Exp[2 Pi I 9/60] + -12 Exp[2 Pi I 10/60] + -12 Exp[2 Pi I 11/60] + -12 Exp[2 Pi I 13/60] + 32 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|"e" -> 6 Exp[2 Pi I/12], "m" -> 5|>,
                <|
                  "e" -> (1 + -1 Exp[2 Pi I 2/60] + -1 Exp[2 Pi I 5/60] + Exp[2 Pi I 8/60] + -1 Exp[2 Pi I 10/60] + 2 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (3 + -1 Exp[2 Pi I 2/60] + -1 Exp[2 Pi I 4/60] + 15 Exp[2 Pi I 5/60] + -1 Exp[2 Pi I 6/60] + -18 Exp[2 Pi I 7/60] + Exp[2 Pi I 8/60] + -1 Exp[2 Pi I 10/60] + 18 Exp[2 Pi I 13/60] + Exp[2 Pi I 14/60] + -15 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (84 + -36 Exp[2 Pi I 2/60] + -36 Exp[2 Pi I 4/60] + -6 Exp[2 Pi I 5/60] + -36 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -24 Exp[2 Pi I 10/60] + 36 Exp[2 Pi I 14/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (60 + -36 Exp[2 Pi I 2/60] + -36 Exp[2 Pi I 4/60] + -18 Exp[2 Pi I 5/60] + -36 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -12 Exp[2 Pi I 10/60] + 36 Exp[2 Pi I 14/60] + 18 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-60 + -160 Exp[2 Pi I/60] + -20 Exp[2 Pi I 2/60] + -20 Exp[2 Pi I 4/60] + -50 Exp[2 Pi I 5/60] + -20 Exp[2 Pi I 6/60] + 80 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + 160 Exp[2 Pi I 9/60] + 40 Exp[2 Pi I 10/60] + 160 Exp[2 Pi I 11/60] + -80 Exp[2 Pi I 13/60] + 20 Exp[2 Pi I 14/60] + -210 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-225 + 75 Exp[2 Pi I 2/60] + 75 Exp[2 Pi I 4/60] + 225 Exp[2 Pi I 5/60] + 75 Exp[2 Pi I 6/60] + -270 Exp[2 Pi I 7/60] + -75 Exp[2 Pi I 8/60] + 75 Exp[2 Pi I 10/60] + 270 Exp[2 Pi I 13/60] + -75 Exp[2 Pi I 14/60] + -225 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-216 + -96 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + 120 Exp[2 Pi I 4/60] + -12 Exp[2 Pi I 5/60] + 120 Exp[2 Pi I 6/60] + 48 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + 96 Exp[2 Pi I 9/60] + 48 Exp[2 Pi I 10/60] + 96 Exp[2 Pi I 11/60] + -48 Exp[2 Pi I 13/60] + -120 Exp[2 Pi I 14/60] + -108 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (-252 Exp[2 Pi I/12] + 252 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|
                  "e" -> (-216 + 96 Exp[2 Pi I/60] + 120 Exp[2 Pi I 2/60] + 120 Exp[2 Pi I 4/60] + 12 Exp[2 Pi I 5/60] + 120 Exp[2 Pi I 6/60] + -48 Exp[2 Pi I 7/60] + -120 Exp[2 Pi I 8/60] + -96 Exp[2 Pi I 9/60] + 48 Exp[2 Pi I 10/60] + -96 Exp[2 Pi I 11/60] + 48 Exp[2 Pi I 13/60] + -120 Exp[2 Pi I 14/60] + 108 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (225 + -75 Exp[2 Pi I 2/60] + -75 Exp[2 Pi I 4/60] + 225 Exp[2 Pi I 5/60] + -75 Exp[2 Pi I 6/60] + -270 Exp[2 Pi I 7/60] + 75 Exp[2 Pi I 8/60] + -75 Exp[2 Pi I 10/60] + 270 Exp[2 Pi I 13/60] + 75 Exp[2 Pi I 14/60] + -225 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-60 + 160 Exp[2 Pi I/60] + -20 Exp[2 Pi I 2/60] + -20 Exp[2 Pi I 4/60] + 50 Exp[2 Pi I 5/60] + -20 Exp[2 Pi I 6/60] + -80 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + -160 Exp[2 Pi I 9/60] + 40 Exp[2 Pi I 10/60] + -160 Exp[2 Pi I 11/60] + 80 Exp[2 Pi I 13/60] + 20 Exp[2 Pi I 14/60] + 210 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-60 + 36 Exp[2 Pi I 2/60] + 36 Exp[2 Pi I 4/60] + -18 Exp[2 Pi I 5/60] + 36 Exp[2 Pi I 6/60] + -36 Exp[2 Pi I 8/60] + 12 Exp[2 Pi I 10/60] + -36 Exp[2 Pi I 14/60] + 18 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (84 + -36 Exp[2 Pi I 2/60] + -36 Exp[2 Pi I 4/60] + 6 Exp[2 Pi I 5/60] + -36 Exp[2 Pi I 6/60] + 36 Exp[2 Pi I 8/60] + -24 Exp[2 Pi I 10/60] + 36 Exp[2 Pi I 14/60] + 6 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-3 + Exp[2 Pi I 2/60] + Exp[2 Pi I 4/60] + 15 Exp[2 Pi I 5/60] + Exp[2 Pi I 6/60] + -18 Exp[2 Pi I 7/60] + -1 Exp[2 Pi I 8/60] + Exp[2 Pi I 10/60] + 18 Exp[2 Pi I 13/60] + -1 Exp[2 Pi I 14/60] + -15 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> -7|>,
                <|
                  "e" -> (44 Exp[2 Pi I 3/20] + -27 Exp[2 Pi I 5/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-44 Exp[2 Pi I 3/20] + -143 Exp[2 Pi I 5/20] + -44 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-88 Exp[2 Pi I 3/20] + 209 Exp[2 Pi I 5/20] + -88 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (88 Exp[2 Pi I 3/20] + -209 Exp[2 Pi I 5/20] + 88 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (44 Exp[2 Pi I 3/20] + 143 Exp[2 Pi I 5/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-44 Exp[2 Pi I 3/20] + 27 Exp[2 Pi I 5/20] + -44 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> -5 Exp[2 Pi I/4], "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -5, "m" -> -7|>,
                <|"e" -> (17 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> (187 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> (121 + -88 Exp[2 Pi I 2/5] + -88 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (121 + -88 Exp[2 Pi I 2/5] + -88 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> (187 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> (17 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> 5|>,
                <|"e" -> -5, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (2 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|"e" -> 22 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-66 Exp[2 Pi I 3/20] + 33 Exp[2 Pi I 5/20] + -66 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|"e" -> -44 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (-66 Exp[2 Pi I 3/20] + 33 Exp[2 Pi I 5/20] + -66 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|"e" -> 22 Exp[2 Pi I/4], "m" -> 4|>,
                <|
                  "e" -> (2 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> -7|>,
                <|
                  "e" -> (-28 Exp[2 Pi I 3/20] + -35 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-196 Exp[2 Pi I 3/20] + 217 Exp[2 Pi I 5/20] + -196 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-168 Exp[2 Pi I 3/20] + -63 Exp[2 Pi I 5/20] + -168 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (168 Exp[2 Pi I 3/20] + 63 Exp[2 Pi I 5/20] + 168 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (196 Exp[2 Pi I 3/20] + -217 Exp[2 Pi I 5/20] + 196 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (28 Exp[2 Pi I 3/20] + 35 Exp[2 Pi I 5/20] + 28 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> -5 Exp[2 Pi I/4], "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -7|>,
                <|"e" -> (63 + 28 Exp[2 Pi I 2/5] + 28 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> (21 + -196 Exp[2 Pi I 2/5] + -196 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> (231 + 168 Exp[2 Pi I 2/5] + 168 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (231 + 168 Exp[2 Pi I 2/5] + 168 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> (21 + -196 Exp[2 Pi I 2/5] + -196 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> (63 + 28 Exp[2 Pi I 2/5] + 28 Exp[2 Pi I 3/5]), "m" -> 5|>,
                <|"e" -> 5, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (14 Exp[2 Pi I 3/20] + -7 Exp[2 Pi I 5/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|"e" -> -14 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-14 Exp[2 Pi I 3/20] + 7 Exp[2 Pi I 5/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|"e" -> 348 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (-14 Exp[2 Pi I 3/20] + 7 Exp[2 Pi I 5/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|"e" -> -14 Exp[2 Pi I/4], "m" -> 4|>,
                <|
                  "e" -> (14 Exp[2 Pi I 3/20] + -7 Exp[2 Pi I 5/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (12 + -12 Exp[2 Pi I/20] + 9 Exp[2 Pi I 2/20] + -6 Exp[2 Pi I 3/20] + 12 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + 3 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-20 + -64 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -32 Exp[2 Pi I 3/20] + -20 Exp[2 Pi I 4/20] + -32 Exp[2 Pi I 5/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-104 + 208 Exp[2 Pi I/20] + -39 Exp[2 Pi I 2/20] + 26 Exp[2 Pi I 3/20] + -104 Exp[2 Pi I 4/20] + 182 Exp[2 Pi I 5/20] + -91 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|"e" -> 156 Exp[2 Pi I 3/5], "m" -> -4|>,
                <|
                  "e" -> (208 + 104 Exp[2 Pi I/20] + 117 Exp[2 Pi I 2/20] + -26 Exp[2 Pi I 3/20] + 208 Exp[2 Pi I 4/20] + 130 Exp[2 Pi I 5/20] + -65 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-364 + -832 Exp[2 Pi I/20] + 182 Exp[2 Pi I 2/20] + -416 Exp[2 Pi I 3/20] + -364 Exp[2 Pi I 4/20] + -416 Exp[2 Pi I 5/20] + 208 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1092 + 468 Exp[2 Pi I/20] + 741 Exp[2 Pi I 2/20] + 390 Exp[2 Pi I 3/20] + 1092 Exp[2 Pi I 4/20] + 78 Exp[2 Pi I 5/20] + -39 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -312 Exp[2 Pi I 3/5], "m" -> 0|>,
                <|
                  "e" -> (-1092 + 468 Exp[2 Pi I/20] + -741 Exp[2 Pi I 2/20] + 390 Exp[2 Pi I 3/20] + -1092 Exp[2 Pi I 4/20] + 78 Exp[2 Pi I 5/20] + -39 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-364 + 832 Exp[2 Pi I/20] + 182 Exp[2 Pi I 2/20] + 416 Exp[2 Pi I 3/20] + -364 Exp[2 Pi I 4/20] + 416 Exp[2 Pi I 5/20] + -208 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-208 + 104 Exp[2 Pi I/20] + -117 Exp[2 Pi I 2/20] + -26 Exp[2 Pi I 3/20] + -208 Exp[2 Pi I 4/20] + 130 Exp[2 Pi I 5/20] + -65 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 156 Exp[2 Pi I 3/5], "m" -> 4|>,
                <|
                  "e" -> (104 + 208 Exp[2 Pi I/20] + 39 Exp[2 Pi I 2/20] + 26 Exp[2 Pi I 3/20] + 104 Exp[2 Pi I 4/20] + 182 Exp[2 Pi I 5/20] + -91 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-20 + 64 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + 32 Exp[2 Pi I 3/20] + -20 Exp[2 Pi I 4/20] + 32 Exp[2 Pi I 5/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-12 + -12 Exp[2 Pi I/20] + -9 Exp[2 Pi I 2/20] + -6 Exp[2 Pi I 3/20] + -12 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + 3 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-9 Exp[2 Pi I/20] + -12 Exp[2 Pi I 2/20] + 3 Exp[2 Pi I 3/20] + 21 Exp[2 Pi I 4/20] + 3 Exp[2 Pi I 5/20] + -12 Exp[2 Pi I 6/20] + -9 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (48 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + -16 Exp[2 Pi I 3/20] + -10 Exp[2 Pi I 4/20] + -16 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 6/20] + 48 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-39 Exp[2 Pi I/20] + -208 Exp[2 Pi I 2/20] + 65 Exp[2 Pi I 3/20] + 325 Exp[2 Pi I 4/20] + 65 Exp[2 Pi I 5/20] + -208 Exp[2 Pi I 6/20] + -39 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|"e" -> 156 Exp[2 Pi I/5], "m" -> -4|>,
                <|
                  "e" -> (-117 Exp[2 Pi I/20] + 104 Exp[2 Pi I 2/20] + 91 Exp[2 Pi I 3/20] + -143 Exp[2 Pi I 4/20] + 91 Exp[2 Pi I 5/20] + 104 Exp[2 Pi I 6/20] + -117 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (624 Exp[2 Pi I/20] + 364 Exp[2 Pi I 2/20] + -208 Exp[2 Pi I 3/20] + -182 Exp[2 Pi I 4/20] + -208 Exp[2 Pi I 5/20] + 364 Exp[2 Pi I 6/20] + 624 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (741 Exp[2 Pi I/20] + -468 Exp[2 Pi I 2/20] + -351 Exp[2 Pi I 3/20] + 897 Exp[2 Pi I 4/20] + -351 Exp[2 Pi I 5/20] + -468 Exp[2 Pi I 6/20] + 741 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> -312 Exp[2 Pi I/5], "m" -> 0|>,
                <|
                  "e" -> (741 Exp[2 Pi I/20] + 468 Exp[2 Pi I 2/20] + -351 Exp[2 Pi I 3/20] + -897 Exp[2 Pi I 4/20] + -351 Exp[2 Pi I 5/20] + 468 Exp[2 Pi I 6/20] + 741 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-624 Exp[2 Pi I/20] + 364 Exp[2 Pi I 2/20] + 208 Exp[2 Pi I 3/20] + -182 Exp[2 Pi I 4/20] + 208 Exp[2 Pi I 5/20] + 364 Exp[2 Pi I 6/20] + -624 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-117 Exp[2 Pi I/20] + -104 Exp[2 Pi I 2/20] + 91 Exp[2 Pi I 3/20] + 143 Exp[2 Pi I 4/20] + 91 Exp[2 Pi I 5/20] + -104 Exp[2 Pi I 6/20] + -117 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 156 Exp[2 Pi I/5], "m" -> 4|>,
                <|
                  "e" -> (-39 Exp[2 Pi I/20] + 208 Exp[2 Pi I 2/20] + 65 Exp[2 Pi I 3/20] + -325 Exp[2 Pi I 4/20] + 65 Exp[2 Pi I 5/20] + 208 Exp[2 Pi I 6/20] + -39 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-48 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + 16 Exp[2 Pi I 3/20] + -10 Exp[2 Pi I 4/20] + 16 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 6/20] + -48 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-9 Exp[2 Pi I/20] + 12 Exp[2 Pi I 2/20] + 3 Exp[2 Pi I 3/20] + -21 Exp[2 Pi I 4/20] + 3 Exp[2 Pi I 5/20] + 12 Exp[2 Pi I 6/20] + -9 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (12 + -9 Exp[2 Pi I/20] + -12 Exp[2 Pi I 2/20] + 18 Exp[2 Pi I 3/20] + -12 Exp[2 Pi I 5/20] + 9 Exp[2 Pi I 6/20] + 6 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-20 + 48 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + -96 Exp[2 Pi I 3/20] + 64 Exp[2 Pi I 5/20] + 10 Exp[2 Pi I 6/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (208 + -39 Exp[2 Pi I/20] + -208 Exp[2 Pi I 2/20] + 78 Exp[2 Pi I 3/20] + -104 Exp[2 Pi I 5/20] + 117 Exp[2 Pi I 6/20] + -26 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (156 + 156 Exp[2 Pi I/5] + 156 Exp[2 Pi I 2/5] + 156 Exp[2 Pi I 3/5]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-104 + -117 Exp[2 Pi I/20] + 104 Exp[2 Pi I 2/20] + 234 Exp[2 Pi I 3/20] + -208 Exp[2 Pi I 5/20] + -39 Exp[2 Pi I 6/20] + 26 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-364 + 624 Exp[2 Pi I/20] + 364 Exp[2 Pi I 2/20] + -1248 Exp[2 Pi I 3/20] + 832 Exp[2 Pi I 5/20] + 182 Exp[2 Pi I 6/20] + -416 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (468 + 741 Exp[2 Pi I/20] + -468 Exp[2 Pi I 2/20] + -1482 Exp[2 Pi I 3/20] + 1092 Exp[2 Pi I 5/20] + 429 Exp[2 Pi I 6/20] + -390 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-312 + -312 Exp[2 Pi I/5] + -312 Exp[2 Pi I 2/5] + -312 Exp[2 Pi I 3/5]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-468 + 741 Exp[2 Pi I/20] + 468 Exp[2 Pi I 2/20] + -1482 Exp[2 Pi I 3/20] + 1092 Exp[2 Pi I 5/20] + -429 Exp[2 Pi I 6/20] + -390 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-364 + -624 Exp[2 Pi I/20] + 364 Exp[2 Pi I 2/20] + 1248 Exp[2 Pi I 3/20] + -832 Exp[2 Pi I 5/20] + 182 Exp[2 Pi I 6/20] + 416 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (104 + -117 Exp[2 Pi I/20] + -104 Exp[2 Pi I 2/20] + 234 Exp[2 Pi I 3/20] + -208 Exp[2 Pi I 5/20] + 39 Exp[2 Pi I 6/20] + 26 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (156 + 156 Exp[2 Pi I/5] + 156 Exp[2 Pi I 2/5] + 156 Exp[2 Pi I 3/5]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-208 + -39 Exp[2 Pi I/20] + 208 Exp[2 Pi I 2/20] + 78 Exp[2 Pi I 3/20] + -104 Exp[2 Pi I 5/20] + -117 Exp[2 Pi I 6/20] + -26 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-20 + -48 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + 96 Exp[2 Pi I 3/20] + -64 Exp[2 Pi I 5/20] + 10 Exp[2 Pi I 6/20] + 32 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-12 + -9 Exp[2 Pi I/20] + 12 Exp[2 Pi I 2/20] + 18 Exp[2 Pi I 3/20] + -12 Exp[2 Pi I 5/20] + -9 Exp[2 Pi I 6/20] + 6 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-21 + -12 Exp[2 Pi I/20] + 9 Exp[2 Pi I 2/20] + 9 Exp[2 Pi I 3/20] + -9 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + 21 Exp[2 Pi I 6/20] + 18 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (10 + -64 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + 48 Exp[2 Pi I 3/20] + -10 Exp[2 Pi I 4/20] + -32 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + 96 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (143 + 208 Exp[2 Pi I/20] + -39 Exp[2 Pi I 2/20] + -117 Exp[2 Pi I 3/20] + 39 Exp[2 Pi I 4/20] + 26 Exp[2 Pi I 5/20] + -143 Exp[2 Pi I 6/20] + -234 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|"e" -> -156 Exp[2 Pi I 2/5], "m" -> -4|>,
                <|
                  "e" -> (-325 + 104 Exp[2 Pi I/20] + 117 Exp[2 Pi I 2/20] + -39 Exp[2 Pi I 3/20] + -117 Exp[2 Pi I 4/20] + -26 Exp[2 Pi I 5/20] + 325 Exp[2 Pi I 6/20] + -78 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (182 + -832 Exp[2 Pi I/20] + 182 Exp[2 Pi I 2/20] + 624 Exp[2 Pi I 3/20] + -182 Exp[2 Pi I 4/20] + -416 Exp[2 Pi I 5/20] + -182 Exp[2 Pi I 6/20] + 1248 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-1833 + 468 Exp[2 Pi I/20] + 741 Exp[2 Pi I 2/20] + -429 Exp[2 Pi I 3/20] + -741 Exp[2 Pi I 4/20] + 390 Exp[2 Pi I 5/20] + 1833 Exp[2 Pi I 6/20] + -858 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> 312 Exp[2 Pi I 2/5], "m" -> 0|>,
                <|
                  "e" -> (1833 + 468 Exp[2 Pi I/20] + -741 Exp[2 Pi I 2/20] + -429 Exp[2 Pi I 3/20] + 741 Exp[2 Pi I 4/20] + 390 Exp[2 Pi I 5/20] + -1833 Exp[2 Pi I 6/20] + -858 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (182 + 832 Exp[2 Pi I/20] + 182 Exp[2 Pi I 2/20] + -624 Exp[2 Pi I 3/20] + -182 Exp[2 Pi I 4/20] + 416 Exp[2 Pi I 5/20] + -182 Exp[2 Pi I 6/20] + -1248 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (325 + 104 Exp[2 Pi I/20] + -117 Exp[2 Pi I 2/20] + -39 Exp[2 Pi I 3/20] + 117 Exp[2 Pi I 4/20] + -26 Exp[2 Pi I 5/20] + -325 Exp[2 Pi I 6/20] + -78 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> -156 Exp[2 Pi I 2/5], "m" -> 4|>,
                <|
                  "e" -> (-143 + 208 Exp[2 Pi I/20] + 39 Exp[2 Pi I 2/20] + -117 Exp[2 Pi I 3/20] + -39 Exp[2 Pi I 4/20] + 26 Exp[2 Pi I 5/20] + 143 Exp[2 Pi I 6/20] + -234 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (10 + 64 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -48 Exp[2 Pi I 3/20] + -10 Exp[2 Pi I 4/20] + 32 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + -96 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (21 + -12 Exp[2 Pi I/20] + -9 Exp[2 Pi I 2/20] + 9 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 4/20] + -6 Exp[2 Pi I 5/20] + -21 Exp[2 Pi I 6/20] + 18 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (60 + 75 Exp[2 Pi I/12] + -30 Exp[2 Pi I 3/12]), "m" -> -7|>,
                <|
                  "e" -> (-202 + -124 Exp[2 Pi I/60] + -68 Exp[2 Pi I 2/60] + 136 Exp[2 Pi I 4/60] + -88 Exp[2 Pi I 5/60] + 136 Exp[2 Pi I 6/60] + 124 Exp[2 Pi I 7/60] + 68 Exp[2 Pi I 8/60] + 124 Exp[2 Pi I 9/60] + -66 Exp[2 Pi I 10/60] + 124 Exp[2 Pi I 11/60] + -124 Exp[2 Pi I 13/60] + -136 Exp[2 Pi I 14/60] + -124 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-88 + -132 Exp[2 Pi I/60] + 176 Exp[2 Pi I 4/60] + 245 Exp[2 Pi I 5/60] + 176 Exp[2 Pi I 6/60] + 220 Exp[2 Pi I 7/60] + 132 Exp[2 Pi I 9/60] + 180 Exp[2 Pi I 10/60] + 132 Exp[2 Pi I 11/60] + -220 Exp[2 Pi I 13/60] + -176 Exp[2 Pi I 14/60] + -86 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (756 + -144 Exp[2 Pi I/60] + -96 Exp[2 Pi I 2/60] + 192 Exp[2 Pi I 4/60] + 1272 Exp[2 Pi I 5/60] + 192 Exp[2 Pi I 6/60] + 144 Exp[2 Pi I 7/60] + 96 Exp[2 Pi I 8/60] + 144 Exp[2 Pi I 9/60] + 948 Exp[2 Pi I 10/60] + 144 Exp[2 Pi I 11/60] + -144 Exp[2 Pi I 13/60] + -192 Exp[2 Pi I 14/60] + -144 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-572 + -1540 Exp[2 Pi I/60] + -1232 Exp[2 Pi I 2/60] + 1232 Exp[2 Pi I 4/60] + 1287 Exp[2 Pi I 5/60] + 1232 Exp[2 Pi I 6/60] + 924 Exp[2 Pi I 7/60] + 1232 Exp[2 Pi I 8/60] + 1540 Exp[2 Pi I 9/60] + 616 Exp[2 Pi I 10/60] + 1540 Exp[2 Pi I 11/60] + -924 Exp[2 Pi I 13/60] + -1232 Exp[2 Pi I 14/60] + -1562 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (1562 + 484 Exp[2 Pi I/60] + 308 Exp[2 Pi I 2/60] + -616 Exp[2 Pi I 4/60] + 1408 Exp[2 Pi I 5/60] + -616 Exp[2 Pi I 6/60] + -484 Exp[2 Pi I 7/60] + -308 Exp[2 Pi I 8/60] + -484 Exp[2 Pi I 9/60] + 946 Exp[2 Pi I 10/60] + -484 Exp[2 Pi I 11/60] + 484 Exp[2 Pi I 13/60] + 616 Exp[2 Pi I 14/60] + 484 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-528 + -792 Exp[2 Pi I/60] + 1056 Exp[2 Pi I 4/60] + -1815 Exp[2 Pi I 5/60] + 1056 Exp[2 Pi I 6/60] + 1320 Exp[2 Pi I 7/60] + 792 Exp[2 Pi I 9/60] + -3300 Exp[2 Pi I 10/60] + 792 Exp[2 Pi I 11/60] + -1320 Exp[2 Pi I 13/60] + -1056 Exp[2 Pi I 14/60] + -2706 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (-1320 + -2640 Exp[2 Pi I/12] + -1320 Exp[2 Pi I 2/12]), "m" -> 0|>,
                <|
                  "e" -> (4356 + 1320 Exp[2 Pi I/60] + 1056 Exp[2 Pi I 2/60] + -1056 Exp[2 Pi I 4/60] + 3729 Exp[2 Pi I 5/60] + -1056 Exp[2 Pi I 6/60] + -792 Exp[2 Pi I 7/60] + -1056 Exp[2 Pi I 8/60] + -1320 Exp[2 Pi I 9/60] + -528 Exp[2 Pi I 10/60] + -1320 Exp[2 Pi I 11/60] + 792 Exp[2 Pi I 13/60] + 1056 Exp[2 Pi I 14/60] + -594 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-1430 + -308 Exp[2 Pi I/60] + -220 Exp[2 Pi I 2/60] + 440 Exp[2 Pi I 4/60] + -1496 Exp[2 Pi I 5/60] + 440 Exp[2 Pi I 6/60] + 308 Exp[2 Pi I 7/60] + 220 Exp[2 Pi I 8/60] + 308 Exp[2 Pi I 9/60] + -990 Exp[2 Pi I 10/60] + 308 Exp[2 Pi I 11/60] + -308 Exp[2 Pi I 13/60] + -440 Exp[2 Pi I 14/60] + -308 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (616 + 924 Exp[2 Pi I/60] + -1232 Exp[2 Pi I 4/60] + -1265 Exp[2 Pi I 5/60] + -1232 Exp[2 Pi I 6/60] + -1540 Exp[2 Pi I 7/60] + -924 Exp[2 Pi I 9/60] + -660 Exp[2 Pi I 10/60] + -924 Exp[2 Pi I 11/60] + 1540 Exp[2 Pi I 13/60] + 1232 Exp[2 Pi I 14/60] + 902 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-1356 + 144 Exp[2 Pi I/60] + 96 Exp[2 Pi I 2/60] + -192 Exp[2 Pi I 4/60] + -2472 Exp[2 Pi I 5/60] + -192 Exp[2 Pi I 6/60] + -144 Exp[2 Pi I 7/60] + -96 Exp[2 Pi I 8/60] + -144 Exp[2 Pi I 9/60] + -1548 Exp[2 Pi I 10/60] + -144 Exp[2 Pi I 11/60] + 144 Exp[2 Pi I 13/60] + 192 Exp[2 Pi I 14/60] + 144 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-4 + 220 Exp[2 Pi I/60] + 176 Exp[2 Pi I 2/60] + -176 Exp[2 Pi I 4/60] + -291 Exp[2 Pi I 5/60] + -176 Exp[2 Pi I 6/60] + -132 Exp[2 Pi I 7/60] + -176 Exp[2 Pi I 8/60] + -220 Exp[2 Pi I 9/60] + -88 Exp[2 Pi I 10/60] + -220 Exp[2 Pi I 11/60] + 132 Exp[2 Pi I 13/60] + 176 Exp[2 Pi I 14/60] + 266 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (70 + -52 Exp[2 Pi I/60] + -20 Exp[2 Pi I 2/60] + 40 Exp[2 Pi I 4/60] + 176 Exp[2 Pi I 5/60] + 40 Exp[2 Pi I 6/60] + 52 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + 52 Exp[2 Pi I 9/60] + 110 Exp[2 Pi I 10/60] + 52 Exp[2 Pi I 11/60] + -52 Exp[2 Pi I 13/60] + -40 Exp[2 Pi I 14/60] + -52 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-45 Exp[2 Pi I/12] + -60 Exp[2 Pi I 2/12] + -30 Exp[2 Pi I 3/12]),
                  "m" -> 7
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (15 Exp[2 Pi I/12] + -15 Exp[2 Pi I 3/12]), "m" -> -7|>,
                <|
                  "e" -> (44 + 8 Exp[2 Pi I/60] + 44 Exp[2 Pi I 2/60] + -44 Exp[2 Pi I 4/60] + -52 Exp[2 Pi I 5/60] + -44 Exp[2 Pi I 6/60] + -4 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 8/60] + -8 Exp[2 Pi I 9/60] + -22 Exp[2 Pi I 10/60] + -8 Exp[2 Pi I 11/60] + 4 Exp[2 Pi I 13/60] + 44 Exp[2 Pi I 14/60] + -44 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-23 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 13/60] + 23 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-96 Exp[2 Pi I/60] + -176 Exp[2 Pi I 5/60] + 48 Exp[2 Pi I 7/60] + 96 Exp[2 Pi I 9/60] + 300 Exp[2 Pi I 10/60] + 96 Exp[2 Pi I 11/60] + -48 Exp[2 Pi I 13/60] + -272 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (11 Exp[2 Pi I 5/60] + -308 Exp[2 Pi I 7/60] + 308 Exp[2 Pi I 13/60] + -11 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-44 + -88 Exp[2 Pi I/60] + -44 Exp[2 Pi I 2/60] + 44 Exp[2 Pi I 4/60] + 572 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 6/60] + 44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 8/60] + 88 Exp[2 Pi I 9/60] + 22 Exp[2 Pi I 10/60] + 88 Exp[2 Pi I 11/60] + -44 Exp[2 Pi I 13/60] + -44 Exp[2 Pi I 14/60] + 484 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (957 Exp[2 Pi I 5/60] + 264 Exp[2 Pi I 7/60] + -264 Exp[2 Pi I 13/60] + -957 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (1320 + 1320 Exp[2 Pi I/3]), "m" -> 0|>,
                <|
                  "e" -> (957 Exp[2 Pi I 5/60] + 264 Exp[2 Pi I 7/60] + -264 Exp[2 Pi I 13/60] + -957 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-44 + 88 Exp[2 Pi I/60] + -44 Exp[2 Pi I 2/60] + 44 Exp[2 Pi I 4/60] + -572 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 6/60] + -44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 8/60] + -88 Exp[2 Pi I 9/60] + 22 Exp[2 Pi I 10/60] + -88 Exp[2 Pi I 11/60] + 44 Exp[2 Pi I 13/60] + -44 Exp[2 Pi I 14/60] + -484 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (11 Exp[2 Pi I 5/60] + -308 Exp[2 Pi I 7/60] + 308 Exp[2 Pi I 13/60] + -11 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (96 Exp[2 Pi I/60] + 176 Exp[2 Pi I 5/60] + -48 Exp[2 Pi I 7/60] + -96 Exp[2 Pi I 9/60] + 300 Exp[2 Pi I 10/60] + -96 Exp[2 Pi I 11/60] + 48 Exp[2 Pi I 13/60] + 272 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-23 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 13/60] + 23 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (44 + -8 Exp[2 Pi I/60] + 44 Exp[2 Pi I 2/60] + -44 Exp[2 Pi I 4/60] + 52 Exp[2 Pi I 5/60] + -44 Exp[2 Pi I 6/60] + 4 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 8/60] + 8 Exp[2 Pi I 9/60] + -22 Exp[2 Pi I 10/60] + 8 Exp[2 Pi I 11/60] + -4 Exp[2 Pi I 13/60] + 44 Exp[2 Pi I 14/60] + 44 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> (15 Exp[2 Pi I/12] + -15 Exp[2 Pi I 3/12]), "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (3 + -6 Exp[2 Pi I 3/20] + 6 Exp[2 Pi I 4/20] + 3 Exp[2 Pi I 5/20] + -6 Exp[2 Pi I 6/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> 22 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (13 + -18 Exp[2 Pi I 3/20] + -18 Exp[2 Pi I 4/20] + -13 Exp[2 Pi I 5/20] + 18 Exp[2 Pi I 6/20] + -18 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-120 Exp[2 Pi I 3/20] + 60 Exp[2 Pi I 5/20] + -120 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-121 + -66 Exp[2 Pi I 3/20] + 66 Exp[2 Pi I 4/20] + -121 Exp[2 Pi I 5/20] + -66 Exp[2 Pi I 6/20] + -66 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> -22 Exp[2 Pi I/4], "m" -> -2|>,
                <|
                  "e" -> (297 + 330 Exp[2 Pi I 3/20] + 330 Exp[2 Pi I 4/20] + -297 Exp[2 Pi I 5/20] + -330 Exp[2 Pi I 6/20] + 330 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-528 Exp[2 Pi I 3/20] + 264 Exp[2 Pi I 5/20] + -528 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (297 + -330 Exp[2 Pi I 3/20] + 330 Exp[2 Pi I 4/20] + 297 Exp[2 Pi I 5/20] + -330 Exp[2 Pi I 6/20] + -330 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -22 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (-121 + 66 Exp[2 Pi I 3/20] + 66 Exp[2 Pi I 4/20] + 121 Exp[2 Pi I 5/20] + -66 Exp[2 Pi I 6/20] + 66 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-120 Exp[2 Pi I 3/20] + 60 Exp[2 Pi I 5/20] + -120 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (13 + 18 Exp[2 Pi I 3/20] + -18 Exp[2 Pi I 4/20] + 13 Exp[2 Pi I 5/20] + 18 Exp[2 Pi I 6/20] + 18 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> 22 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (3 + 6 Exp[2 Pi I 3/20] + 6 Exp[2 Pi I 4/20] + -3 Exp[2 Pi I 5/20] + -6 Exp[2 Pi I 6/20] + 6 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> 15 Exp[2 Pi I/12], "m" -> -7|>,
                <|
                  "e" -> (22 + -4 Exp[2 Pi I/60] + 44 Exp[2 Pi I 2/60] + -52 Exp[2 Pi I 5/60] + -4 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 8/60] + 4 Exp[2 Pi I 9/60] + -22 Exp[2 Pi I 10/60] + 4 Exp[2 Pi I 11/60] + 4 Exp[2 Pi I 13/60] + 100 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-44 Exp[2 Pi I/60] + -23 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 9/60] + 44 Exp[2 Pi I 11/60] + -44 Exp[2 Pi I 13/60] + -44 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-300 + 48 Exp[2 Pi I/60] + -176 Exp[2 Pi I 5/60] + 48 Exp[2 Pi I 7/60] + -48 Exp[2 Pi I 9/60] + 300 Exp[2 Pi I 10/60] + -48 Exp[2 Pi I 11/60] + -48 Exp[2 Pi I 13/60] + 400 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (308 Exp[2 Pi I/60] + 11 Exp[2 Pi I 5/60] + -308 Exp[2 Pi I 7/60] + -308 Exp[2 Pi I 9/60] + -308 Exp[2 Pi I 11/60] + 308 Exp[2 Pi I 13/60] + 308 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-22 + 44 Exp[2 Pi I/60] + -44 Exp[2 Pi I 2/60] + 572 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 8/60] + -44 Exp[2 Pi I 9/60] + 22 Exp[2 Pi I 10/60] + -44 Exp[2 Pi I 11/60] + -44 Exp[2 Pi I 13/60] + -1100 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-264 Exp[2 Pi I/60] + 957 Exp[2 Pi I 5/60] + 264 Exp[2 Pi I 7/60] + 264 Exp[2 Pi I 9/60] + 264 Exp[2 Pi I 11/60] + -264 Exp[2 Pi I 13/60] + -264 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> 1320 Exp[2 Pi I/3], "m" -> 0|>,
                <|
                  "e" -> (-264 Exp[2 Pi I/60] + 957 Exp[2 Pi I 5/60] + 264 Exp[2 Pi I 7/60] + 264 Exp[2 Pi I 9/60] + 264 Exp[2 Pi I 11/60] + -264 Exp[2 Pi I 13/60] + -264 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-22 + -44 Exp[2 Pi I/60] + -44 Exp[2 Pi I 2/60] + -572 Exp[2 Pi I 5/60] + -44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 8/60] + 44 Exp[2 Pi I 9/60] + 22 Exp[2 Pi I 10/60] + 44 Exp[2 Pi I 11/60] + 44 Exp[2 Pi I 13/60] + 1100 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (308 Exp[2 Pi I/60] + 11 Exp[2 Pi I 5/60] + -308 Exp[2 Pi I 7/60] + -308 Exp[2 Pi I 9/60] + -308 Exp[2 Pi I 11/60] + 308 Exp[2 Pi I 13/60] + 308 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-300 + -48 Exp[2 Pi I/60] + 176 Exp[2 Pi I 5/60] + -48 Exp[2 Pi I 7/60] + 48 Exp[2 Pi I 9/60] + 300 Exp[2 Pi I 10/60] + 48 Exp[2 Pi I 11/60] + 48 Exp[2 Pi I 13/60] + -400 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-44 Exp[2 Pi I/60] + -23 Exp[2 Pi I 5/60] + 44 Exp[2 Pi I 7/60] + 44 Exp[2 Pi I 9/60] + 44 Exp[2 Pi I 11/60] + -44 Exp[2 Pi I 13/60] + -44 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (22 + 4 Exp[2 Pi I/60] + 44 Exp[2 Pi I 2/60] + 52 Exp[2 Pi I 5/60] + 4 Exp[2 Pi I 7/60] + -44 Exp[2 Pi I 8/60] + -4 Exp[2 Pi I 9/60] + -22 Exp[2 Pi I 10/60] + -4 Exp[2 Pi I 11/60] + -4 Exp[2 Pi I 13/60] + -100 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> 15 Exp[2 Pi I/12], "m" -> 7|>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-60 + -45 Exp[2 Pi I/12] + 60 Exp[2 Pi I 2/12] + 75 Exp[2 Pi I 3/12]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-200 + -20 Exp[2 Pi I 2/60] + -20 Exp[2 Pi I 4/60] + -176 Exp[2 Pi I 5/60] + -20 Exp[2 Pi I 6/60] + -52 Exp[2 Pi I 7/60] + 20 Exp[2 Pi I 8/60] + 110 Exp[2 Pi I 10/60] + 52 Exp[2 Pi I 13/60] + 20 Exp[2 Pi I 14/60] + 176 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-268 + -88 Exp[2 Pi I/60] + -176 Exp[2 Pi I 2/60] + -291 Exp[2 Pi I 5/60] + -132 Exp[2 Pi I 7/60] + 176 Exp[2 Pi I 8/60] + 88 Exp[2 Pi I 9/60] + 88 Exp[2 Pi I 10/60] + 88 Exp[2 Pi I 11/60] + 132 Exp[2 Pi I 13/60] + 157 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (3000 + 96 Exp[2 Pi I 2/60] + 96 Exp[2 Pi I 4/60] + 2472 Exp[2 Pi I 5/60] + 96 Exp[2 Pi I 6/60] + 144 Exp[2 Pi I 7/60] + -96 Exp[2 Pi I 8/60] + -1548 Exp[2 Pi I 10/60] + -144 Exp[2 Pi I 13/60] + -96 Exp[2 Pi I 14/60] + -2472 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-44 + 616 Exp[2 Pi I/60] + -1232 Exp[2 Pi I 4/60] + -1265 Exp[2 Pi I 5/60] + -1232 Exp[2 Pi I 6/60] + -1540 Exp[2 Pi I 7/60] + -616 Exp[2 Pi I 9/60] + 660 Exp[2 Pi I 10/60] + -616 Exp[2 Pi I 11/60] + 1540 Exp[2 Pi I 13/60] + 1232 Exp[2 Pi I 14/60] + 1903 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (2200 + -220 Exp[2 Pi I 2/60] + -220 Exp[2 Pi I 4/60] + 1496 Exp[2 Pi I 5/60] + -220 Exp[2 Pi I 6/60] + -308 Exp[2 Pi I 7/60] + 220 Exp[2 Pi I 8/60] + -990 Exp[2 Pi I 10/60] + 308 Exp[2 Pi I 13/60] + 220 Exp[2 Pi I 14/60] + -1496 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (2772 + -528 Exp[2 Pi I/60] + -1056 Exp[2 Pi I 2/60] + 3729 Exp[2 Pi I 5/60] + -792 Exp[2 Pi I 7/60] + 1056 Exp[2 Pi I 8/60] + 528 Exp[2 Pi I 9/60] + 528 Exp[2 Pi I 10/60] + 528 Exp[2 Pi I 11/60] + 792 Exp[2 Pi I 13/60] + -2343 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (2640 + 2640 Exp[2 Pi I/12] + -1320 Exp[2 Pi I 2/12] + -2640 Exp[2 Pi I 3/12]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-3828 + -528 Exp[2 Pi I/60] + 1056 Exp[2 Pi I 4/60] + -1815 Exp[2 Pi I 5/60] + 1056 Exp[2 Pi I 6/60] + 1320 Exp[2 Pi I 7/60] + 528 Exp[2 Pi I 9/60] + 3300 Exp[2 Pi I 10/60] + 528 Exp[2 Pi I 11/60] + -1320 Exp[2 Pi I 13/60] + -1056 Exp[2 Pi I 14/60] + 3201 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-2200 + 308 Exp[2 Pi I 2/60] + 308 Exp[2 Pi I 4/60] + -1408 Exp[2 Pi I 5/60] + 308 Exp[2 Pi I 6/60] + 484 Exp[2 Pi I 7/60] + -308 Exp[2 Pi I 8/60] + 946 Exp[2 Pi I 10/60] + -484 Exp[2 Pi I 13/60] + -308 Exp[2 Pi I 14/60] + 1408 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (1276 + 616 Exp[2 Pi I/60] + 1232 Exp[2 Pi I 2/60] + 1287 Exp[2 Pi I 5/60] + 924 Exp[2 Pi I 7/60] + -1232 Exp[2 Pi I 8/60] + -616 Exp[2 Pi I 9/60] + -616 Exp[2 Pi I 10/60] + -616 Exp[2 Pi I 11/60] + -924 Exp[2 Pi I 13/60] + -649 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-1800 + -96 Exp[2 Pi I 2/60] + -96 Exp[2 Pi I 4/60] + -1272 Exp[2 Pi I 5/60] + -96 Exp[2 Pi I 6/60] + -144 Exp[2 Pi I 7/60] + 96 Exp[2 Pi I 8/60] + 948 Exp[2 Pi I 10/60] + 144 Exp[2 Pi I 13/60] + 96 Exp[2 Pi I 14/60] + 1272 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (92 + -88 Exp[2 Pi I/60] + 176 Exp[2 Pi I 4/60] + 245 Exp[2 Pi I 5/60] + 176 Exp[2 Pi I 6/60] + 220 Exp[2 Pi I 7/60] + 88 Exp[2 Pi I 9/60] + -180 Exp[2 Pi I 10/60] + 88 Exp[2 Pi I 11/60] + -220 Exp[2 Pi I 13/60] + -176 Exp[2 Pi I 14/60] + -379 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (200 + -68 Exp[2 Pi I 2/60] + -68 Exp[2 Pi I 4/60] + 88 Exp[2 Pi I 5/60] + -68 Exp[2 Pi I 6/60] + -124 Exp[2 Pi I 7/60] + 68 Exp[2 Pi I 8/60] + -66 Exp[2 Pi I 10/60] + 124 Exp[2 Pi I 13/60] + 68 Exp[2 Pi I 14/60] + -88 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> (60 + 75 Exp[2 Pi I/12] + -45 Exp[2 Pi I 3/12]), "m" -> 7|>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (20 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-216 Exp[2 Pi I 3/20] + -117 Exp[2 Pi I 5/20] + -216 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|"e" -> -39 Exp[2 Pi I/4], "m" -> -3|>,
                <|
                  "e" -> (-572 Exp[2 Pi I 3/20] + -429 Exp[2 Pi I 5/20] + -572 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-572 Exp[2 Pi I 3/20] + -429 Exp[2 Pi I 5/20] + -572 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -39 Exp[2 Pi I/4], "m" -> 3|>,
                <|
                  "e" -> (-216 Exp[2 Pi I 3/20] + -117 Exp[2 Pi I 5/20] + -216 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (20 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (7 + 24 Exp[2 Pi I 2/5] + 24 Exp[2 Pi I 3/5]), "m" -> -7|>,
                <|"e" -> (135 + 180 Exp[2 Pi I 2/5] + 180 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> (-117 + 156 Exp[2 Pi I 2/5] + 156 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> 715, "m" -> -1|>,
                <|"e" -> -715, "m" -> 1|>,
                <|"e" -> (117 + -156 Exp[2 Pi I 2/5] + -156 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> (-135 + -180 Exp[2 Pi I 2/5] + -180 Exp[2 Pi I 3/5]), "m" -> 5|>,
                <|"e" -> (-7 + -24 Exp[2 Pi I 2/5] + -24 Exp[2 Pi I 3/5]), "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (6 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 5/20] + 6 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|"e" -> -30 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (52 Exp[2 Pi I 3/20] + -26 Exp[2 Pi I 5/20] + 52 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|"e" -> 858 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> -858 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (-52 Exp[2 Pi I 3/20] + 26 Exp[2 Pi I 5/20] + -52 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|"e" -> 30 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (-6 Exp[2 Pi I 3/20] + 3 Exp[2 Pi I 5/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-2 + 8 Exp[2 Pi I/20] + Exp[2 Pi I 2/20] + 4 Exp[2 Pi I 3/20] + -2 Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (36 + 28 Exp[2 Pi I/20] + 26 Exp[2 Pi I 2/20] + 16 Exp[2 Pi I 3/20] + 36 Exp[2 Pi I 4/20] + 12 Exp[2 Pi I 5/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> 30 Exp[2 Pi I 3/5], "m" -> -6|>,
                <|
                  "e" -> (-28 + -252 Exp[2 Pi I/20] + 14 Exp[2 Pi I 2/20] + -56 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 4/20] + -196 Exp[2 Pi I 5/20] + 98 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-252 + 224 Exp[2 Pi I/20] + 126 Exp[2 Pi I 2/20] + 112 Exp[2 Pi I 3/20] + -252 Exp[2 Pi I 4/20] + 112 Exp[2 Pi I 5/20] + -56 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-420 + -252 Exp[2 Pi I/20] + -294 Exp[2 Pi I 2/20] + -168 Exp[2 Pi I 3/20] + -420 Exp[2 Pi I 4/20] + -84 Exp[2 Pi I 5/20] + 42 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> -154 Exp[2 Pi I 3/5], "m" -> -2|>,
                <|
                  "e" -> (924 + -484 Exp[2 Pi I/20] + 638 Exp[2 Pi I 2/20] + -352 Exp[2 Pi I 3/20] + 924 Exp[2 Pi I 4/20] + -132 Exp[2 Pi I 5/20] + 66 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (1584 Exp[2 Pi I/20] + 792 Exp[2 Pi I 3/20] + 792 Exp[2 Pi I 5/20] + -396 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (924 + 484 Exp[2 Pi I/20] + 638 Exp[2 Pi I 2/20] + 352 Exp[2 Pi I 3/20] + 924 Exp[2 Pi I 4/20] + 132 Exp[2 Pi I 5/20] + -66 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> 154 Exp[2 Pi I 3/5], "m" -> 2|>,
                <|
                  "e" -> (-420 + 252 Exp[2 Pi I/20] + -294 Exp[2 Pi I 2/20] + 168 Exp[2 Pi I 3/20] + -420 Exp[2 Pi I 4/20] + 84 Exp[2 Pi I 5/20] + -42 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (252 + 224 Exp[2 Pi I/20] + -126 Exp[2 Pi I 2/20] + 112 Exp[2 Pi I 3/20] + 252 Exp[2 Pi I 4/20] + 112 Exp[2 Pi I 5/20] + -56 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-28 + 252 Exp[2 Pi I/20] + 14 Exp[2 Pi I 2/20] + 56 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 4/20] + 196 Exp[2 Pi I 5/20] + -98 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> -30 Exp[2 Pi I 3/5], "m" -> 6|>,
                <|
                  "e" -> (36 + -28 Exp[2 Pi I/20] + 26 Exp[2 Pi I 2/20] + -16 Exp[2 Pi I 3/20] + 36 Exp[2 Pi I 4/20] + -12 Exp[2 Pi I 5/20] + 6 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (2 + 8 Exp[2 Pi I/20] + -1 Exp[2 Pi I 2/20] + 4 Exp[2 Pi I 3/20] + 2 Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-6 Exp[2 Pi I/20] + 2 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + 2 Exp[2 Pi I 6/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (26 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + 50 Exp[2 Pi I 4/20] + -10 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 6/20] + 26 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> 30 Exp[2 Pi I/5], "m" -> -6|>,
                <|
                  "e" -> (-14 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + -42 Exp[2 Pi I 3/20] + 406 Exp[2 Pi I 4/20] + -42 Exp[2 Pi I 5/20] + -252 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-168 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + 56 Exp[2 Pi I 3/20] + -126 Exp[2 Pi I 4/20] + 56 Exp[2 Pi I 5/20] + 252 Exp[2 Pi I 6/20] + -168 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-294 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + 126 Exp[2 Pi I 3/20] + -462 Exp[2 Pi I 4/20] + 126 Exp[2 Pi I 5/20] + 252 Exp[2 Pi I 6/20] + -294 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> -154 Exp[2 Pi I/5], "m" -> -2|>,
                <|
                  "e" -> (-638 Exp[2 Pi I/20] + -484 Exp[2 Pi I 2/20] + 286 Exp[2 Pi I 3/20] + 902 Exp[2 Pi I 4/20] + 286 Exp[2 Pi I 5/20] + -484 Exp[2 Pi I 6/20] + -638 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-1188 Exp[2 Pi I/20] + 396 Exp[2 Pi I 3/20] + 396 Exp[2 Pi I 5/20] + -1188 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (638 Exp[2 Pi I/20] + -484 Exp[2 Pi I 2/20] + -286 Exp[2 Pi I 3/20] + 902 Exp[2 Pi I 4/20] + -286 Exp[2 Pi I 5/20] + -484 Exp[2 Pi I 6/20] + 638 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> 154 Exp[2 Pi I/5], "m" -> 2|>,
                <|
                  "e" -> (294 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + -126 Exp[2 Pi I 3/20] + -462 Exp[2 Pi I 4/20] + -126 Exp[2 Pi I 5/20] + 252 Exp[2 Pi I 6/20] + 294 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-168 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + 56 Exp[2 Pi I 3/20] + 126 Exp[2 Pi I 4/20] + 56 Exp[2 Pi I 5/20] + -252 Exp[2 Pi I 6/20] + -168 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (14 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + 42 Exp[2 Pi I 3/20] + 406 Exp[2 Pi I 4/20] + 42 Exp[2 Pi I 5/20] + -252 Exp[2 Pi I 6/20] + 14 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> -30 Exp[2 Pi I/5], "m" -> 6|>,
                <|
                  "e" -> (-26 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + 50 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -28 Exp[2 Pi I 6/20] + -26 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-6 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + -2 Exp[2 Pi I 6/20] + -6 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-2 + -6 Exp[2 Pi I/20] + 2 Exp[2 Pi I 2/20] + 12 Exp[2 Pi I 3/20] + -8 Exp[2 Pi I 5/20] + Exp[2 Pi I 6/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (28 + 26 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + -52 Exp[2 Pi I 3/20] + 36 Exp[2 Pi I 5/20] + 22 Exp[2 Pi I 6/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (30 + 30 Exp[2 Pi I/5] + 30 Exp[2 Pi I 2/5] + 30 Exp[2 Pi I 3/5]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (252 + -14 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + 28 Exp[2 Pi I 3/20] + 28 Exp[2 Pi I 5/20] + 154 Exp[2 Pi I 6/20] + 56 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-252 + -168 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + 336 Exp[2 Pi I 3/20] + -224 Exp[2 Pi I 5/20] + 126 Exp[2 Pi I 6/20] + 112 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-252 + -294 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + 588 Exp[2 Pi I 3/20] + -420 Exp[2 Pi I 5/20] + -210 Exp[2 Pi I 6/20] + 168 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-154 + -154 Exp[2 Pi I/5] + -154 Exp[2 Pi I 2/5] + -154 Exp[2 Pi I 3/5]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (484 + -638 Exp[2 Pi I/20] + -484 Exp[2 Pi I 2/20] + 1276 Exp[2 Pi I 3/20] + -924 Exp[2 Pi I 5/20] + 418 Exp[2 Pi I 6/20] + 352 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-1188 Exp[2 Pi I/20] + 2376 Exp[2 Pi I 3/20] + -1584 Exp[2 Pi I 5/20] + 792 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (484 + 638 Exp[2 Pi I/20] + -484 Exp[2 Pi I 2/20] + -1276 Exp[2 Pi I 3/20] + 924 Exp[2 Pi I 5/20] + 418 Exp[2 Pi I 6/20] + -352 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (154 + 154 Exp[2 Pi I/5] + 154 Exp[2 Pi I 2/5] + 154 Exp[2 Pi I 3/5]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-252 + 294 Exp[2 Pi I/20] + 252 Exp[2 Pi I 2/20] + -588 Exp[2 Pi I 3/20] + 420 Exp[2 Pi I 5/20] + -210 Exp[2 Pi I 6/20] + -168 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (252 + -168 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + 336 Exp[2 Pi I 3/20] + -224 Exp[2 Pi I 5/20] + -126 Exp[2 Pi I 6/20] + 112 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (252 + 14 Exp[2 Pi I/20] + -252 Exp[2 Pi I 2/20] + -28 Exp[2 Pi I 3/20] + -28 Exp[2 Pi I 5/20] + 154 Exp[2 Pi I 6/20] + -56 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-30 + -30 Exp[2 Pi I/5] + -30 Exp[2 Pi I 2/5] + -30 Exp[2 Pi I 3/5]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (28 + -26 Exp[2 Pi I/20] + -28 Exp[2 Pi I 2/20] + 52 Exp[2 Pi I 3/20] + -36 Exp[2 Pi I 5/20] + 22 Exp[2 Pi I 6/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (2 + -6 Exp[2 Pi I/20] + -2 Exp[2 Pi I 2/20] + 12 Exp[2 Pi I 3/20] + -8 Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 6/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (1 + 8 Exp[2 Pi I/20] + Exp[2 Pi I 2/20] + -6 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 6/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-62 + 28 Exp[2 Pi I/20] + 26 Exp[2 Pi I 2/20] + -22 Exp[2 Pi I 3/20] + -26 Exp[2 Pi I 4/20] + 16 Exp[2 Pi I 5/20] + 62 Exp[2 Pi I 6/20] + -44 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> -30 Exp[2 Pi I 2/5], "m" -> -6|>,
                <|
                  "e" -> (14 + -252 Exp[2 Pi I/20] + 14 Exp[2 Pi I 2/20] + 154 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20] + -56 Exp[2 Pi I 5/20] + -14 Exp[2 Pi I 6/20] + 308 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (126 + 224 Exp[2 Pi I/20] + 126 Exp[2 Pi I 2/20] + -168 Exp[2 Pi I 3/20] + -126 Exp[2 Pi I 4/20] + 112 Exp[2 Pi I 5/20] + -126 Exp[2 Pi I 6/20] + -336 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (714 + -252 Exp[2 Pi I/20] + -294 Exp[2 Pi I 2/20] + 210 Exp[2 Pi I 3/20] + 294 Exp[2 Pi I 4/20] + -168 Exp[2 Pi I 5/20] + -714 Exp[2 Pi I 6/20] + 420 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> 154 Exp[2 Pi I 2/5], "m" -> -2|>,
                <|
                  "e" -> (-1562 + -484 Exp[2 Pi I/20] + 638 Exp[2 Pi I 2/20] + 418 Exp[2 Pi I 3/20] + -638 Exp[2 Pi I 4/20] + -352 Exp[2 Pi I 5/20] + 1562 Exp[2 Pi I 6/20] + 836 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (1584 Exp[2 Pi I/20] + -1188 Exp[2 Pi I 3/20] + 792 Exp[2 Pi I 5/20] + -2376 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-1562 + 484 Exp[2 Pi I/20] + 638 Exp[2 Pi I 2/20] + -418 Exp[2 Pi I 3/20] + -638 Exp[2 Pi I 4/20] + 352 Exp[2 Pi I 5/20] + 1562 Exp[2 Pi I 6/20] + -836 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -154 Exp[2 Pi I 2/5], "m" -> 2|>,
                <|
                  "e" -> (714 + 252 Exp[2 Pi I/20] + -294 Exp[2 Pi I 2/20] + -210 Exp[2 Pi I 3/20] + 294 Exp[2 Pi I 4/20] + 168 Exp[2 Pi I 5/20] + -714 Exp[2 Pi I 6/20] + -420 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-126 + 224 Exp[2 Pi I/20] + -126 Exp[2 Pi I 2/20] + -168 Exp[2 Pi I 3/20] + 126 Exp[2 Pi I 4/20] + 112 Exp[2 Pi I 5/20] + 126 Exp[2 Pi I 6/20] + -336 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (14 + 252 Exp[2 Pi I/20] + 14 Exp[2 Pi I 2/20] + -154 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 4/20] + 56 Exp[2 Pi I 5/20] + -14 Exp[2 Pi I 6/20] + -308 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> 30 Exp[2 Pi I 2/5], "m" -> 6|>,
                <|
                  "e" -> (-62 + -28 Exp[2 Pi I/20] + 26 Exp[2 Pi I 2/20] + 22 Exp[2 Pi I 3/20] + -26 Exp[2 Pi I 4/20] + -16 Exp[2 Pi I 5/20] + 62 Exp[2 Pi I 6/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-1 + 8 Exp[2 Pi I/20] + -1 Exp[2 Pi I 2/20] + -6 Exp[2 Pi I 3/20] + Exp[2 Pi I 4/20] + 4 Exp[2 Pi I 5/20] + Exp[2 Pi I 6/20] + -12 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (40 + 86 Exp[2 Pi I/60] + -55 Exp[2 Pi I 2/60] + 110 Exp[2 Pi I 4/60] + -188 Exp[2 Pi I 5/60] + 110 Exp[2 Pi I 6/60] + -86 Exp[2 Pi I 7/60] + 55 Exp[2 Pi I 8/60] + -86 Exp[2 Pi I 9/60] + 150 Exp[2 Pi I 10/60] + -86 Exp[2 Pi I 11/60] + 86 Exp[2 Pi I 13/60] + -110 Exp[2 Pi I 14/60] + 86 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|"e" -> 640 Exp[2 Pi I/4], "m" -> -7|>,
                <|
                  "e" -> (-2064 + 3568 Exp[2 Pi I/60] + -936 Exp[2 Pi I 2/60] + 1872 Exp[2 Pi I 4/60] + -4672 Exp[2 Pi I 5/60] + 1872 Exp[2 Pi I 6/60] + -3568 Exp[2 Pi I 7/60] + 936 Exp[2 Pi I 8/60] + -3568 Exp[2 Pi I 9/60] + -192 Exp[2 Pi I 10/60] + -3568 Exp[2 Pi I 11/60] + 3568 Exp[2 Pi I 13/60] + -1872 Exp[2 Pi I 14/60] + 3568 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (4480 + -3072 Exp[2 Pi I/60] + 3200 Exp[2 Pi I 2/60] + -5120 Exp[2 Pi I 4/60] + 896 Exp[2 Pi I 5/60] + -5120 Exp[2 Pi I 6/60] + -3200 Exp[2 Pi I 8/60] + 3072 Exp[2 Pi I 9/60] + -1408 Exp[2 Pi I 10/60] + 3072 Exp[2 Pi I 11/60] + 5120 Exp[2 Pi I 14/60] + -2432 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (1248 + -1144 Exp[2 Pi I/60] + 2204 Exp[2 Pi I 2/60] + -4408 Exp[2 Pi I 4/60] + 1584 Exp[2 Pi I 5/60] + -4408 Exp[2 Pi I 6/60] + 1144 Exp[2 Pi I 7/60] + -2204 Exp[2 Pi I 8/60] + 1144 Exp[2 Pi I 9/60] + -3160 Exp[2 Pi I 10/60] + 1144 Exp[2 Pi I 11/60] + -1144 Exp[2 Pi I 13/60] + 4408 Exp[2 Pi I 14/60] + -1144 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (12416 + 384 Exp[2 Pi I 2/60] + -1024 Exp[2 Pi I 4/60] + 2560 Exp[2 Pi I 5/60] + -1024 Exp[2 Pi I 6/60] + 5120 Exp[2 Pi I 7/60] + -384 Exp[2 Pi I 8/60] + 19328 Exp[2 Pi I 10/60] + -5120 Exp[2 Pi I 13/60] + 1024 Exp[2 Pi I 14/60] + -8064 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (5136 + -28464 Exp[2 Pi I/60] + 5992 Exp[2 Pi I 2/60] + -11984 Exp[2 Pi I 4/60] + -10816 Exp[2 Pi I 5/60] + -11984 Exp[2 Pi I 6/60] + 28464 Exp[2 Pi I 7/60] + -5992 Exp[2 Pi I 8/60] + 28464 Exp[2 Pi I 9/60] + -6848 Exp[2 Pi I 10/60] + 28464 Exp[2 Pi I 11/60] + -28464 Exp[2 Pi I 13/60] + 11984 Exp[2 Pi I 14/60] + -28464 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-12544 + -14080 Exp[2 Pi I 2/60] + 22528 Exp[2 Pi I 4/60] + -16512 Exp[2 Pi I 5/60] + 22528 Exp[2 Pi I 6/60] + 14080 Exp[2 Pi I 8/60] + 10496 Exp[2 Pi I 10/60] + -22528 Exp[2 Pi I 14/60] + 16512 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-8784 + -10908 Exp[2 Pi I/60] + -1290 Exp[2 Pi I 2/60] + 2580 Exp[2 Pi I 4/60] + 19800 Exp[2 Pi I 5/60] + 2580 Exp[2 Pi I 6/60] + 10908 Exp[2 Pi I 7/60] + 1290 Exp[2 Pi I 8/60] + 10908 Exp[2 Pi I 9/60] + -6204 Exp[2 Pi I 10/60] + 10908 Exp[2 Pi I 11/60] + -10908 Exp[2 Pi I 13/60] + -2580 Exp[2 Pi I 14/60] + -10908 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-12032 + -8448 Exp[2 Pi I 2/60] + 22528 Exp[2 Pi I 4/60] + 22528 Exp[2 Pi I 6/60] + 8448 Exp[2 Pi I 8/60] + 9984 Exp[2 Pi I 10/60] + -22528 Exp[2 Pi I 14/60] + -16512 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (5776 + -26352 Exp[2 Pi I/60] + 1768 Exp[2 Pi I 2/60] + -3536 Exp[2 Pi I 4/60] + -8384 Exp[2 Pi I 5/60] + -3536 Exp[2 Pi I 6/60] + 26352 Exp[2 Pi I 7/60] + -1768 Exp[2 Pi I 8/60] + 26352 Exp[2 Pi I 9/60] + 2240 Exp[2 Pi I 10/60] + 26352 Exp[2 Pi I 11/60] + -26352 Exp[2 Pi I 13/60] + 3536 Exp[2 Pi I 14/60] + -26352 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (20352 + -5120 Exp[2 Pi I/60] + 640 Exp[2 Pi I 2/60] + -1024 Exp[2 Pi I 4/60] + -5504 Exp[2 Pi I 5/60] + -1024 Exp[2 Pi I 6/60] + -640 Exp[2 Pi I 8/60] + 5120 Exp[2 Pi I 9/60] + 11392 Exp[2 Pi I 10/60] + 5120 Exp[2 Pi I 11/60] + 1024 Exp[2 Pi I 14/60] + 2944 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (6496 + -1208 Exp[2 Pi I/60] + 2076 Exp[2 Pi I 2/60] + -4152 Exp[2 Pi I 4/60] + -1104 Exp[2 Pi I 5/60] + -4152 Exp[2 Pi I 6/60] + 1208 Exp[2 Pi I 7/60] + -2076 Exp[2 Pi I 8/60] + 1208 Exp[2 Pi I 9/60] + 2344 Exp[2 Pi I 10/60] + 1208 Exp[2 Pi I 11/60] + -1208 Exp[2 Pi I 13/60] + 4152 Exp[2 Pi I 14/60] + -1208 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (3712 + 1920 Exp[2 Pi I 2/60] + -5120 Exp[2 Pi I 4/60] + 1536 Exp[2 Pi I 5/60] + -5120 Exp[2 Pi I 6/60] + 3072 Exp[2 Pi I 7/60] + -1920 Exp[2 Pi I 8/60] + -640 Exp[2 Pi I 10/60] + -3072 Exp[2 Pi I 13/60] + 5120 Exp[2 Pi I 14/60] + -640 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (1136 + 2864 Exp[2 Pi I/60] + 472 Exp[2 Pi I 2/60] + -944 Exp[2 Pi I 4/60] + -3776 Exp[2 Pi I 5/60] + -944 Exp[2 Pi I 6/60] + -2864 Exp[2 Pi I 7/60] + -472 Exp[2 Pi I 8/60] + -2864 Exp[2 Pi I 9/60] + 192 Exp[2 Pi I 10/60] + -2864 Exp[2 Pi I 11/60] + 2864 Exp[2 Pi I 13/60] + 944 Exp[2 Pi I 14/60] + 2864 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> (640 Exp[2 Pi I/12] + -640 Exp[2 Pi I 3/12]), "m" -> 7|>,
                <|
                  "e" -> (-24 + 118 Exp[2 Pi I/60] + 9 Exp[2 Pi I 2/60] + -18 Exp[2 Pi I 4/60] + -124 Exp[2 Pi I 5/60] + -18 Exp[2 Pi I 6/60] + -118 Exp[2 Pi I 7/60] + -9 Exp[2 Pi I 8/60] + -118 Exp[2 Pi I 9/60] + -42 Exp[2 Pi I 10/60] + -118 Exp[2 Pi I 11/60] + 118 Exp[2 Pi I 13/60] + 18 Exp[2 Pi I 14/60] + 118 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (39 + 284 Exp[2 Pi I/60] + 39 Exp[2 Pi I 2/60] + -39 Exp[2 Pi I 4/60] + 104 Exp[2 Pi I 5/60] + -39 Exp[2 Pi I 6/60] + -142 Exp[2 Pi I 7/60] + -39 Exp[2 Pi I 8/60] + -284 Exp[2 Pi I 9/60] + -252 Exp[2 Pi I 10/60] + -284 Exp[2 Pi I 11/60] + 142 Exp[2 Pi I 13/60] + 39 Exp[2 Pi I 14/60] + 388 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|"e" -> (-960 Exp[2 Pi I/12] + 960 Exp[2 Pi I 3/12]), "m" -> -7|>,
                <|
                  "e" -> (2952 + -416 Exp[2 Pi I/60] + 2952 Exp[2 Pi I 2/60] + -2952 Exp[2 Pi I 4/60] + -32 Exp[2 Pi I 5/60] + -2952 Exp[2 Pi I 6/60] + 208 Exp[2 Pi I 7/60] + -2952 Exp[2 Pi I 8/60] + 416 Exp[2 Pi I 9/60] + 912 Exp[2 Pi I 10/60] + 416 Exp[2 Pi I 11/60] + -208 Exp[2 Pi I 13/60] + 2952 Exp[2 Pi I 14/60] + -448 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (128 + 640 Exp[2 Pi I 2/60] + 640 Exp[2 Pi I 4/60] + -960 Exp[2 Pi I 5/60] + 640 Exp[2 Pi I 6/60] + -4608 Exp[2 Pi I 7/60] + -640 Exp[2 Pi I 8/60] + -384 Exp[2 Pi I 10/60] + 4608 Exp[2 Pi I 13/60] + -640 Exp[2 Pi I 14/60] + 960 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (2340 + -17968 Exp[2 Pi I/60] + 2340 Exp[2 Pi I 2/60] + -2340 Exp[2 Pi I 4/60] + 5664 Exp[2 Pi I 5/60] + -2340 Exp[2 Pi I 6/60] + 8984 Exp[2 Pi I 7/60] + -2340 Exp[2 Pi I 8/60] + 17968 Exp[2 Pi I 9/60] + 7536 Exp[2 Pi I 10/60] + 17968 Exp[2 Pi I 11/60] + -8984 Exp[2 Pi I 13/60] + 2340 Exp[2 Pi I 14/60] + -12304 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-7808 + -128 Exp[2 Pi I 2/60] + -128 Exp[2 Pi I 4/60] + 12096 Exp[2 Pi I 5/60] + -128 Exp[2 Pi I 6/60] + 7680 Exp[2 Pi I 7/60] + 128 Exp[2 Pi I 8/60] + 3968 Exp[2 Pi I 10/60] + -7680 Exp[2 Pi I 13/60] + 128 Exp[2 Pi I 14/60] + -12096 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-11592 + 14880 Exp[2 Pi I/60] + -11592 Exp[2 Pi I 2/60] + 11592 Exp[2 Pi I 4/60] + -8288 Exp[2 Pi I 5/60] + 11592 Exp[2 Pi I 6/60] + -7440 Exp[2 Pi I 7/60] + 11592 Exp[2 Pi I 8/60] + -14880 Exp[2 Pi I 9/60] + 23664 Exp[2 Pi I 10/60] + -14880 Exp[2 Pi I 11/60] + 7440 Exp[2 Pi I 13/60] + -11592 Exp[2 Pi I 14/60] + 6592 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (2304 + -2816 Exp[2 Pi I 2/60] + -2816 Exp[2 Pi I 4/60] + -24768 Exp[2 Pi I 5/60] + -2816 Exp[2 Pi I 6/60] + 2816 Exp[2 Pi I 8/60] + 256 Exp[2 Pi I 10/60] + 2816 Exp[2 Pi I 14/60] + 24768 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (2346 + 3048 Exp[2 Pi I/60] + 2346 Exp[2 Pi I 2/60] + -2346 Exp[2 Pi I 4/60] + -23376 Exp[2 Pi I 5/60] + -2346 Exp[2 Pi I 6/60] + -1524 Exp[2 Pi I 7/60] + -2346 Exp[2 Pi I 8/60] + -3048 Exp[2 Pi I 9/60] + -3240 Exp[2 Pi I 10/60] + -3048 Exp[2 Pi I 11/60] + 1524 Exp[2 Pi I 13/60] + 2346 Exp[2 Pi I 14/60] + -20328 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-2304 + 2816 Exp[2 Pi I 2/60] + 2816 Exp[2 Pi I 4/60] + 24768 Exp[2 Pi I 5/60] + 2816 Exp[2 Pi I 6/60] + -2816 Exp[2 Pi I 8/60] + -256 Exp[2 Pi I 10/60] + -2816 Exp[2 Pi I 14/60] + -24768 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (1080 + 10656 Exp[2 Pi I/60] + 1080 Exp[2 Pi I 2/60] + -1080 Exp[2 Pi I 4/60] + -10720 Exp[2 Pi I 5/60] + -1080 Exp[2 Pi I 6/60] + -5328 Exp[2 Pi I 7/60] + -1080 Exp[2 Pi I 8/60] + -10656 Exp[2 Pi I 9/60] + -3600 Exp[2 Pi I 10/60] + -10656 Exp[2 Pi I 11/60] + 5328 Exp[2 Pi I 13/60] + 1080 Exp[2 Pi I 14/60] + -64 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (7808 + 128 Exp[2 Pi I 2/60] + 128 Exp[2 Pi I 4/60] + -12096 Exp[2 Pi I 5/60] + 128 Exp[2 Pi I 6/60] + -7680 Exp[2 Pi I 7/60] + -128 Exp[2 Pi I 8/60] + -3968 Exp[2 Pi I 10/60] + 7680 Exp[2 Pi I 13/60] + -128 Exp[2 Pi I 14/60] + 12096 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (2724 + -17840 Exp[2 Pi I/60] + 2724 Exp[2 Pi I 2/60] + -2724 Exp[2 Pi I 4/60] + 8352 Exp[2 Pi I 5/60] + -2724 Exp[2 Pi I 6/60] + 8920 Exp[2 Pi I 7/60] + -2724 Exp[2 Pi I 8/60] + 17840 Exp[2 Pi I 9/60] + -8976 Exp[2 Pi I 10/60] + 17840 Exp[2 Pi I 11/60] + -8920 Exp[2 Pi I 13/60] + 2724 Exp[2 Pi I 14/60] + -9488 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-128 + -640 Exp[2 Pi I 2/60] + -640 Exp[2 Pi I 4/60] + 960 Exp[2 Pi I 5/60] + -640 Exp[2 Pi I 6/60] + 4608 Exp[2 Pi I 7/60] + 640 Exp[2 Pi I 8/60] + 384 Exp[2 Pi I 10/60] + -4608 Exp[2 Pi I 13/60] + 640 Exp[2 Pi I 14/60] + -960 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-1272 + 992 Exp[2 Pi I/60] + -1272 Exp[2 Pi I 2/60] + 1272 Exp[2 Pi I 4/60] + -928 Exp[2 Pi I 5/60] + 1272 Exp[2 Pi I 6/60] + -496 Exp[2 Pi I 7/60] + 1272 Exp[2 Pi I 8/60] + -992 Exp[2 Pi I 9/60] + -240 Exp[2 Pi I 10/60] + -992 Exp[2 Pi I 11/60] + 496 Exp[2 Pi I 13/60] + -1272 Exp[2 Pi I 14/60] + 64 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> (960 Exp[2 Pi I/12] + -960 Exp[2 Pi I 3/12]), "m" -> 7|>,
                <|
                  "e" -> (-153 + 220 Exp[2 Pi I/60] + -153 Exp[2 Pi I 2/60] + 153 Exp[2 Pi I 4/60] + 40 Exp[2 Pi I 5/60] + 153 Exp[2 Pi I 6/60] + -110 Exp[2 Pi I 7/60] + 153 Exp[2 Pi I 8/60] + -220 Exp[2 Pi I 9/60] + 324 Exp[2 Pi I 10/60] + -220 Exp[2 Pi I 11/60] + 110 Exp[2 Pi I 13/60] + -153 Exp[2 Pi I 14/60] + 260 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 305 Exp[2 Pi I/4], "m" -> -8|>,
                <|
                  "e" -> (-3940 + -1470 Exp[2 Pi I/60] + -640 Exp[2 Pi I 2/60] + 2240 Exp[2 Pi I 4/60] + -1320 Exp[2 Pi I 5/60] + 2240 Exp[2 Pi I 6/60] + 1960 Exp[2 Pi I 7/60] + 640 Exp[2 Pi I 8/60] + 1470 Exp[2 Pi I 9/60] + -680 Exp[2 Pi I 10/60] + 1470 Exp[2 Pi I 11/60] + -1960 Exp[2 Pi I 13/60] + -2240 Exp[2 Pi I 14/60] + -1140 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-840 + -9432 Exp[2 Pi I/60] + -7280 Exp[2 Pi I 2/60] + 3640 Exp[2 Pi I 4/60] + 3640 Exp[2 Pi I 6/60] + 7280 Exp[2 Pi I 8/60] + 9432 Exp[2 Pi I 9/60] + -5600 Exp[2 Pi I 10/60] + 9432 Exp[2 Pi I 11/60] + -3640 Exp[2 Pi I 14/60] + -14726 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (20572 + -5674 Exp[2 Pi I/60] + -6080 Exp[2 Pi I 2/60] + -11944 Exp[2 Pi I 4/60] + 7160 Exp[2 Pi I 5/60] + -11944 Exp[2 Pi I 6/60] + -10040 Exp[2 Pi I 7/60] + 6080 Exp[2 Pi I 8/60] + 5674 Exp[2 Pi I 9/60] + -5240 Exp[2 Pi I 10/60] + 5674 Exp[2 Pi I 11/60] + 10040 Exp[2 Pi I 13/60] + 11944 Exp[2 Pi I 14/60] + -12572 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-2720 + -11440 Exp[2 Pi I/60] + -10560 Exp[2 Pi I 2/60] + 5280 Exp[2 Pi I 4/60] + 5280 Exp[2 Pi I 6/60] + 10560 Exp[2 Pi I 8/60] + 11440 Exp[2 Pi I 9/60] + -5120 Exp[2 Pi I 10/60] + 11440 Exp[2 Pi I 11/60] + -5280 Exp[2 Pi I 14/60] + -25730 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-22012 + -48614 Exp[2 Pi I/60] + -36160 Exp[2 Pi I 2/60] + 37064 Exp[2 Pi I 4/60] + -15400 Exp[2 Pi I 5/60] + 37064 Exp[2 Pi I 6/60] + 16360 Exp[2 Pi I 7/60] + 36160 Exp[2 Pi I 8/60] + 48614 Exp[2 Pi I 9/60] + -25000 Exp[2 Pi I 10/60] + 48614 Exp[2 Pi I 11/60] + -16360 Exp[2 Pi I 13/60] + -37064 Exp[2 Pi I 14/60] + -85972 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-2280 + -10264 Exp[2 Pi I/60] + -19760 Exp[2 Pi I 2/60] + 9880 Exp[2 Pi I 4/60] + 9880 Exp[2 Pi I 6/60] + 19760 Exp[2 Pi I 8/60] + 10264 Exp[2 Pi I 9/60] + -15200 Exp[2 Pi I 10/60] + 10264 Exp[2 Pi I 11/60] + -9880 Exp[2 Pi I 14/60] + -32302 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-74444 + 37438 Exp[2 Pi I/60] + 42880 Exp[2 Pi I 2/60] + 14448 Exp[2 Pi I 4/60] + -23880 Exp[2 Pi I 5/60] + 14448 Exp[2 Pi I 6/60] + 28360 Exp[2 Pi I 7/60] + -42880 Exp[2 Pi I 8/60] + -37438 Exp[2 Pi I 9/60] + 30920 Exp[2 Pi I 10/60] + -37438 Exp[2 Pi I 11/60] + -28360 Exp[2 Pi I 13/60] + -14448 Exp[2 Pi I 14/60] + 59044 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (86404 + 65798 Exp[2 Pi I/60] + 42880 Exp[2 Pi I 2/60] + -57328 Exp[2 Pi I 4/60] + 23880 Exp[2 Pi I 5/60] + -57328 Exp[2 Pi I 6/60] + -28360 Exp[2 Pi I 7/60] + -42880 Exp[2 Pi I 8/60] + -65798 Exp[2 Pi I 9/60] + 30920 Exp[2 Pi I 10/60] + -65798 Exp[2 Pi I 11/60] + 28360 Exp[2 Pi I 13/60] + 57328 Exp[2 Pi I 14/60] + 63524 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (2280 + 10264 Exp[2 Pi I/60] + 19760 Exp[2 Pi I 2/60] + -9880 Exp[2 Pi I 4/60] + -9880 Exp[2 Pi I 6/60] + -19760 Exp[2 Pi I 8/60] + -10264 Exp[2 Pi I 9/60] + 15200 Exp[2 Pi I 10/60] + -10264 Exp[2 Pi I 11/60] + 9880 Exp[2 Pi I 14/60] + 32302 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (10852 + -32254 Exp[2 Pi I/60] + -36160 Exp[2 Pi I 2/60] + -904 Exp[2 Pi I 4/60] + 15400 Exp[2 Pi I 5/60] + -904 Exp[2 Pi I 6/60] + -16360 Exp[2 Pi I 7/60] + 36160 Exp[2 Pi I 8/60] + 32254 Exp[2 Pi I 9/60] + -25000 Exp[2 Pi I 10/60] + 32254 Exp[2 Pi I 11/60] + 16360 Exp[2 Pi I 13/60] + 904 Exp[2 Pi I 14/60] + -85012 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (2720 + 11440 Exp[2 Pi I/60] + 10560 Exp[2 Pi I 2/60] + -5280 Exp[2 Pi I 4/60] + -5280 Exp[2 Pi I 6/60] + -10560 Exp[2 Pi I 8/60] + -11440 Exp[2 Pi I 9/60] + 5120 Exp[2 Pi I 10/60] + -11440 Exp[2 Pi I 11/60] + 5280 Exp[2 Pi I 14/60] + 25730 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-21412 + -15714 Exp[2 Pi I/60] + -6080 Exp[2 Pi I 2/60] + 18024 Exp[2 Pi I 4/60] + -7160 Exp[2 Pi I 5/60] + 18024 Exp[2 Pi I 6/60] + 10040 Exp[2 Pi I 7/60] + 6080 Exp[2 Pi I 8/60] + 15714 Exp[2 Pi I 9/60] + -5240 Exp[2 Pi I 10/60] + 15714 Exp[2 Pi I 11/60] + -10040 Exp[2 Pi I 13/60] + -18024 Exp[2 Pi I 14/60] + -15452 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (840 + 9432 Exp[2 Pi I/60] + 7280 Exp[2 Pi I 2/60] + -3640 Exp[2 Pi I 4/60] + -3640 Exp[2 Pi I 6/60] + -7280 Exp[2 Pi I 8/60] + -9432 Exp[2 Pi I 9/60] + 5600 Exp[2 Pi I 10/60] + -9432 Exp[2 Pi I 11/60] + 3640 Exp[2 Pi I 14/60] + 14726 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (3980 + 490 Exp[2 Pi I/60] + -640 Exp[2 Pi I 2/60] + -1600 Exp[2 Pi I 4/60] + 1320 Exp[2 Pi I 5/60] + -1600 Exp[2 Pi I 6/60] + -1960 Exp[2 Pi I 7/60] + 640 Exp[2 Pi I 8/60] + -490 Exp[2 Pi I 9/60] + -680 Exp[2 Pi I 10/60] + -490 Exp[2 Pi I 11/60] + 1960 Exp[2 Pi I 13/60] + 1600 Exp[2 Pi I 14/60] + -500 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|"e" -> -305 Exp[2 Pi I/4], "m" -> 8|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (324 + -110 Exp[2 Pi I/60] + 153 Exp[2 Pi I 2/60] + 40 Exp[2 Pi I 5/60] + -110 Exp[2 Pi I 7/60] + -153 Exp[2 Pi I 8/60] + 110 Exp[2 Pi I 9/60] + -324 Exp[2 Pi I 10/60] + 110 Exp[2 Pi I 11/60] + 110 Exp[2 Pi I 13/60] + -190 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|"e" -> -960 Exp[2 Pi I/12], "m" -> -7|>,
                <|
                  "e" -> (-240 + -496 Exp[2 Pi I/60] + 1272 Exp[2 Pi I 2/60] + -928 Exp[2 Pi I 5/60] + -496 Exp[2 Pi I 7/60] + -1272 Exp[2 Pi I 8/60] + 496 Exp[2 Pi I 9/60] + 240 Exp[2 Pi I 10/60] + 496 Exp[2 Pi I 11/60] + 496 Exp[2 Pi I 13/60] + 1360 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-896 + 4608 Exp[2 Pi I/60] + -640 Exp[2 Pi I 2/60] + 1280 Exp[2 Pi I 4/60] + -960 Exp[2 Pi I 5/60] + 1280 Exp[2 Pi I 6/60] + -4608 Exp[2 Pi I 7/60] + 640 Exp[2 Pi I 8/60] + -4608 Exp[2 Pi I 9/60] + 384 Exp[2 Pi I 10/60] + -4608 Exp[2 Pi I 11/60] + 4608 Exp[2 Pi I 13/60] + -1280 Exp[2 Pi I 14/60] + 4608 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-8976 + 8920 Exp[2 Pi I/60] + -2724 Exp[2 Pi I 2/60] + 8352 Exp[2 Pi I 5/60] + 8920 Exp[2 Pi I 7/60] + 2724 Exp[2 Pi I 8/60] + -8920 Exp[2 Pi I 9/60] + 8976 Exp[2 Pi I 10/60] + -8920 Exp[2 Pi I 11/60] + -8920 Exp[2 Pi I 13/60] + -7784 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-3712 + -7680 Exp[2 Pi I/60] + 128 Exp[2 Pi I 2/60] + -256 Exp[2 Pi I 4/60] + 12096 Exp[2 Pi I 5/60] + -256 Exp[2 Pi I 6/60] + 7680 Exp[2 Pi I 7/60] + -128 Exp[2 Pi I 8/60] + 7680 Exp[2 Pi I 9/60] + -3968 Exp[2 Pi I 10/60] + 7680 Exp[2 Pi I 11/60] + -7680 Exp[2 Pi I 13/60] + 256 Exp[2 Pi I 14/60] + -7680 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-3600 + -5328 Exp[2 Pi I/60] + -1080 Exp[2 Pi I 2/60] + -10720 Exp[2 Pi I 5/60] + -5328 Exp[2 Pi I 7/60] + 1080 Exp[2 Pi I 8/60] + 5328 Exp[2 Pi I 9/60] + 3600 Exp[2 Pi I 10/60] + 5328 Exp[2 Pi I 11/60] + 5328 Exp[2 Pi I 13/60] + 16112 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (5376 + 2816 Exp[2 Pi I 2/60] + -5632 Exp[2 Pi I 4/60] + -24768 Exp[2 Pi I 5/60] + -5632 Exp[2 Pi I 6/60] + -2816 Exp[2 Pi I 8/60] + -256 Exp[2 Pi I 10/60] + 5632 Exp[2 Pi I 14/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-3240 + -1524 Exp[2 Pi I/60] + -2346 Exp[2 Pi I 2/60] + -23376 Exp[2 Pi I 5/60] + -1524 Exp[2 Pi I 7/60] + 2346 Exp[2 Pi I 8/60] + 1524 Exp[2 Pi I 9/60] + 3240 Exp[2 Pi I 10/60] + 1524 Exp[2 Pi I 11/60] + 1524 Exp[2 Pi I 13/60] + 45228 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-5376 + -2816 Exp[2 Pi I 2/60] + 5632 Exp[2 Pi I 4/60] + 24768 Exp[2 Pi I 5/60] + 5632 Exp[2 Pi I 6/60] + 2816 Exp[2 Pi I 8/60] + 256 Exp[2 Pi I 10/60] + -5632 Exp[2 Pi I 14/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (23664 + -7440 Exp[2 Pi I/60] + 11592 Exp[2 Pi I 2/60] + -8288 Exp[2 Pi I 5/60] + -7440 Exp[2 Pi I 7/60] + -11592 Exp[2 Pi I 8/60] + 7440 Exp[2 Pi I 9/60] + -23664 Exp[2 Pi I 10/60] + 7440 Exp[2 Pi I 11/60] + 7440 Exp[2 Pi I 13/60] + 9136 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (3712 + 7680 Exp[2 Pi I/60] + -128 Exp[2 Pi I 2/60] + 256 Exp[2 Pi I 4/60] + -12096 Exp[2 Pi I 5/60] + 256 Exp[2 Pi I 6/60] + -7680 Exp[2 Pi I 7/60] + 128 Exp[2 Pi I 8/60] + -7680 Exp[2 Pi I 9/60] + 3968 Exp[2 Pi I 10/60] + -7680 Exp[2 Pi I 11/60] + 7680 Exp[2 Pi I 13/60] + -256 Exp[2 Pi I 14/60] + 7680 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (7536 + 8984 Exp[2 Pi I/60] + -2340 Exp[2 Pi I 2/60] + 5664 Exp[2 Pi I 5/60] + 8984 Exp[2 Pi I 7/60] + 2340 Exp[2 Pi I 8/60] + -8984 Exp[2 Pi I 9/60] + -7536 Exp[2 Pi I 10/60] + -8984 Exp[2 Pi I 11/60] + -8984 Exp[2 Pi I 13/60] + -2344 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (896 + -4608 Exp[2 Pi I/60] + 640 Exp[2 Pi I 2/60] + -1280 Exp[2 Pi I 4/60] + 960 Exp[2 Pi I 5/60] + -1280 Exp[2 Pi I 6/60] + 4608 Exp[2 Pi I 7/60] + -640 Exp[2 Pi I 8/60] + 4608 Exp[2 Pi I 9/60] + -384 Exp[2 Pi I 10/60] + 4608 Exp[2 Pi I 11/60] + -4608 Exp[2 Pi I 13/60] + 1280 Exp[2 Pi I 14/60] + -4608 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (912 + 208 Exp[2 Pi I/60] + -2952 Exp[2 Pi I 2/60] + -32 Exp[2 Pi I 5/60] + 208 Exp[2 Pi I 7/60] + 2952 Exp[2 Pi I 8/60] + -208 Exp[2 Pi I 9/60] + -912 Exp[2 Pi I 10/60] + -208 Exp[2 Pi I 11/60] + -208 Exp[2 Pi I 13/60] + 272 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> 960 Exp[2 Pi I/12], "m" -> 7|>,
                <|
                  "e" -> (-252 + -142 Exp[2 Pi I/60] + -39 Exp[2 Pi I 2/60] + 104 Exp[2 Pi I 5/60] + -142 Exp[2 Pi I 7/60] + 39 Exp[2 Pi I 8/60] + 142 Exp[2 Pi I 9/60] + 252 Exp[2 Pi I 10/60] + 142 Exp[2 Pi I 11/60] + 142 Exp[2 Pi I 13/60] + -350 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-75 + -9 Exp[2 Pi I 2/60] + -9 Exp[2 Pi I 4/60] + -124 Exp[2 Pi I 5/60] + -9 Exp[2 Pi I 6/60] + -118 Exp[2 Pi I 7/60] + 9 Exp[2 Pi I 8/60] + 42 Exp[2 Pi I 10/60] + 118 Exp[2 Pi I 13/60] + 9 Exp[2 Pi I 14/60] + 124 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|"e" -> -640 Exp[2 Pi I/12], "m" -> -7|>,
                <|
                  "e" -> (856 + -472 Exp[2 Pi I 2/60] + -472 Exp[2 Pi I 4/60] + -3776 Exp[2 Pi I 5/60] + -472 Exp[2 Pi I 6/60] + -2864 Exp[2 Pi I 7/60] + 472 Exp[2 Pi I 8/60] + -192 Exp[2 Pi I 10/60] + 2864 Exp[2 Pi I 13/60] + 472 Exp[2 Pi I 14/60] + 3776 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-1152 + 3072 Exp[2 Pi I/60] + 1920 Exp[2 Pi I 2/60] + 3200 Exp[2 Pi I 4/60] + -1536 Exp[2 Pi I 5/60] + 3200 Exp[2 Pi I 6/60] + -3072 Exp[2 Pi I 7/60] + -1920 Exp[2 Pi I 8/60] + -3072 Exp[2 Pi I 9/60] + -640 Exp[2 Pi I 10/60] + -3072 Exp[2 Pi I 11/60] + 3072 Exp[2 Pi I 13/60] + -3200 Exp[2 Pi I 14/60] + 3968 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (6764 + -2076 Exp[2 Pi I 2/60] + -2076 Exp[2 Pi I 4/60] + -1104 Exp[2 Pi I 5/60] + -2076 Exp[2 Pi I 6/60] + 1208 Exp[2 Pi I 7/60] + 2076 Exp[2 Pi I 8/60] + -2344 Exp[2 Pi I 10/60] + -1208 Exp[2 Pi I 13/60] + 2076 Exp[2 Pi I 14/60] + 1104 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-31104 + -5120 Exp[2 Pi I/60] + 640 Exp[2 Pi I 2/60] + 384 Exp[2 Pi I 4/60] + 5504 Exp[2 Pi I 5/60] + 384 Exp[2 Pi I 6/60] + -640 Exp[2 Pi I 8/60] + 5120 Exp[2 Pi I 9/60] + 11392 Exp[2 Pi I 10/60] + 5120 Exp[2 Pi I 11/60] + -384 Exp[2 Pi I 14/60] + -2560 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (6248 + -1768 Exp[2 Pi I 2/60] + -1768 Exp[2 Pi I 4/60] + -8384 Exp[2 Pi I 5/60] + -1768 Exp[2 Pi I 6/60] + 26352 Exp[2 Pi I 7/60] + 1768 Exp[2 Pi I 8/60] + -2240 Exp[2 Pi I 10/60] + -26352 Exp[2 Pi I 13/60] + 1768 Exp[2 Pi I 14/60] + 8384 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-6400 + -8448 Exp[2 Pi I 2/60] + -14080 Exp[2 Pi I 4/60] + -14080 Exp[2 Pi I 6/60] + 8448 Exp[2 Pi I 8/60] + 9984 Exp[2 Pi I 10/60] + 14080 Exp[2 Pi I 14/60] + -16512 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-13698 + 1290 Exp[2 Pi I 2/60] + 1290 Exp[2 Pi I 4/60] + 19800 Exp[2 Pi I 5/60] + 1290 Exp[2 Pi I 6/60] + 10908 Exp[2 Pi I 7/60] + -1290 Exp[2 Pi I 8/60] + 6204 Exp[2 Pi I 10/60] + -10908 Exp[2 Pi I 13/60] + -1290 Exp[2 Pi I 14/60] + -19800 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-12032 + -14080 Exp[2 Pi I 2/60] + -8448 Exp[2 Pi I 4/60] + 16512 Exp[2 Pi I 5/60] + -8448 Exp[2 Pi I 6/60] + 14080 Exp[2 Pi I 8/60] + 10496 Exp[2 Pi I 10/60] + 8448 Exp[2 Pi I 14/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-7704 + -5992 Exp[2 Pi I 2/60] + -5992 Exp[2 Pi I 4/60] + -10816 Exp[2 Pi I 5/60] + -5992 Exp[2 Pi I 6/60] + 28464 Exp[2 Pi I 7/60] + 5992 Exp[2 Pi I 8/60] + 6848 Exp[2 Pi I 10/60] + -28464 Exp[2 Pi I 13/60] + 5992 Exp[2 Pi I 14/60] + 10816 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-31360 + 5120 Exp[2 Pi I/60] + 384 Exp[2 Pi I 2/60] + 640 Exp[2 Pi I 4/60] + -2560 Exp[2 Pi I 5/60] + 640 Exp[2 Pi I 6/60] + -5120 Exp[2 Pi I 7/60] + -384 Exp[2 Pi I 8/60] + -5120 Exp[2 Pi I 9/60] + 19328 Exp[2 Pi I 10/60] + -5120 Exp[2 Pi I 11/60] + 5120 Exp[2 Pi I 13/60] + -640 Exp[2 Pi I 14/60] + -384 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-4116 + -2204 Exp[2 Pi I 2/60] + -2204 Exp[2 Pi I 4/60] + 1584 Exp[2 Pi I 5/60] + -2204 Exp[2 Pi I 6/60] + 1144 Exp[2 Pi I 7/60] + 2204 Exp[2 Pi I 8/60] + 3160 Exp[2 Pi I 10/60] + -1144 Exp[2 Pi I 13/60] + 2204 Exp[2 Pi I 14/60] + -1584 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (128 + -3072 Exp[2 Pi I/60] + 3200 Exp[2 Pi I 2/60] + 1920 Exp[2 Pi I 4/60] + -896 Exp[2 Pi I 5/60] + 1920 Exp[2 Pi I 6/60] + -3200 Exp[2 Pi I 8/60] + 3072 Exp[2 Pi I 9/60] + -1408 Exp[2 Pi I 10/60] + 3072 Exp[2 Pi I 11/60] + -1920 Exp[2 Pi I 14/60] + -1536 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-1320 + 936 Exp[2 Pi I 2/60] + 936 Exp[2 Pi I 4/60] + -4672 Exp[2 Pi I 5/60] + 936 Exp[2 Pi I 6/60] + -3568 Exp[2 Pi I 7/60] + -936 Exp[2 Pi I 8/60] + 192 Exp[2 Pi I 10/60] + 3568 Exp[2 Pi I 13/60] + -936 Exp[2 Pi I 14/60] + 4672 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|"e" -> 640 Exp[2 Pi I/4], "m" -> 7|>,
                <|
                  "e" -> (245 + 55 Exp[2 Pi I 2/60] + 55 Exp[2 Pi I 4/60] + -188 Exp[2 Pi I 5/60] + 55 Exp[2 Pi I 6/60] + -86 Exp[2 Pi I 7/60] + -55 Exp[2 Pi I 8/60] + -150 Exp[2 Pi I 10/60] + 86 Exp[2 Pi I 13/60] + -55 Exp[2 Pi I 14/60] + 188 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (19540780917 + -38876410233 Exp[2 Pi I/60] + 7584880162 Exp[2 Pi I 2/60] + -15169760324 Exp[2 Pi I 4/60] + 50585400120 Exp[2 Pi I 5/60] + -15169760324 Exp[2 Pi I 6/60] + 38876410233 Exp[2 Pi I 7/60] + -7584880162 Exp[2 Pi I 8/60] + 38876410233 Exp[2 Pi I 9/60] + 4371020593 Exp[2 Pi I 10/60] + 38876410233 Exp[2 Pi I 11/60] + -38876410233 Exp[2 Pi I 13/60] + 15169760324 Exp[2 Pi I 14/60] + -38876410233 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-141733070348 + -12386800256 Exp[2 Pi I/60] + -107675065196 Exp[2 Pi I 2/60] + 276326220832 Exp[2 Pi I 4/60] + -89633657940 Exp[2 Pi I 5/60] + 276326220832 Exp[2 Pi I 6/60] + -55745974256 Exp[2 Pi I 7/60] + 107675065196 Exp[2 Pi I 8/60] + 12386800256 Exp[2 Pi I 9/60] + 71541296444 Exp[2 Pi I 10/60] + 12386800256 Exp[2 Pi I 11/60] + 55745974256 Exp[2 Pi I 13/60] + -276326220832 Exp[2 Pi I 14/60] + 41733864664 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (152967026460 + 364254993900 Exp[2 Pi I/60] + 82699689240 Exp[2 Pi I 2/60] + -165399378480 Exp[2 Pi I 4/60] + -335766757140 Exp[2 Pi I 5/60] + -165399378480 Exp[2 Pi I 6/60] + -364254993900 Exp[2 Pi I 7/60] + -82699689240 Exp[2 Pi I 8/60] + -364254993900 Exp[2 Pi I 9/60] + -12432352020 Exp[2 Pi I 10/60] + -364254993900 Exp[2 Pi I 11/60] + 364254993900 Exp[2 Pi I 13/60] + 165399378480 Exp[2 Pi I 14/60] + 364254993900 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (147944474020 + 267974210560 Exp[2 Pi I/60] + -375928664860 Exp[2 Pi I 2/60] + 607191122720 Exp[2 Pi I 4/60] + 212374571500 Exp[2 Pi I 5/60] + 607191122720 Exp[2 Pi I 6/60] + -77640941840 Exp[2 Pi I 7/60] + 375928664860 Exp[2 Pi I 8/60] + -267974210560 Exp[2 Pi I 9/60] + 636292837740 Exp[2 Pi I 10/60] + -267974210560 Exp[2 Pi I 11/60] + 77640941840 Exp[2 Pi I 13/60] + -607191122720 Exp[2 Pi I 14/60] + -150881584840 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-809831950200 + -350879747400 Exp[2 Pi I/60] + -584449866000 Exp[2 Pi I 2/60] + 1168899732000 Exp[2 Pi I 4/60] + -3004059736860 Exp[2 Pi I 5/60] + 1168899732000 Exp[2 Pi I 6/60] + 350879747400 Exp[2 Pi I 7/60] + 584449866000 Exp[2 Pi I 8/60] + 350879747400 Exp[2 Pi I 9/60] + 359067781800 Exp[2 Pi I 10/60] + 350879747400 Exp[2 Pi I 11/60] + -350879747400 Exp[2 Pi I 13/60] + -1168899732000 Exp[2 Pi I 14/60] + -350879747400 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (558877677540 + 363193194000 Exp[2 Pi I/60] + -837346922412 Exp[2 Pi I 2/60] + 1460157744864 Exp[2 Pi I 4/60] + -2069870551476 Exp[2 Pi I 5/60] + 1460157744864 Exp[2 Pi I 6/60] + -3015185540640 Exp[2 Pi I 7/60] + 837346922412 Exp[2 Pi I 8/60] + -363193194000 Exp[2 Pi I 9/60] + 1732135365324 Exp[2 Pi I 10/60] + -363193194000 Exp[2 Pi I 11/60] + 3015185540640 Exp[2 Pi I 13/60] + -1460157744864 Exp[2 Pi I 14/60] + 1802808250152 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-84272643364 + 2942557152444 Exp[2 Pi I/60] + 151160451624 Exp[2 Pi I 2/60] + -302320903248 Exp[2 Pi I 4/60] + -4330833811668 Exp[2 Pi I 5/60] + -302320903248 Exp[2 Pi I 6/60] + -2942557152444 Exp[2 Pi I 7/60] + -151160451624 Exp[2 Pi I 8/60] + -2942557152444 Exp[2 Pi I 9/60] + -386593546612 Exp[2 Pi I 10/60] + -2942557152444 Exp[2 Pi I 11/60] + 2942557152444 Exp[2 Pi I 13/60] + 302320903248 Exp[2 Pi I 14/60] + 2942557152444 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (5902335018580 + -227781932560 Exp[2 Pi I/60] + 3884897120260 Exp[2 Pi I 2/60] + -5442193970720 Exp[2 Pi I 4/60] + -2464062786900 Exp[2 Pi I 5/60] + -5442193970720 Exp[2 Pi I 6/60] + -1133417016160 Exp[2 Pi I 7/60] + -3884897120260 Exp[2 Pi I 8/60] + 227781932560 Exp[2 Pi I 9/60] + -1648274838340 Exp[2 Pi I 10/60] + 227781932560 Exp[2 Pi I 11/60] + 1133417016160 Exp[2 Pi I 13/60] + 5442193970720 Exp[2 Pi I 14/60] + 3765109523240 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (899399363850 + 6591313973790 Exp[2 Pi I/60] + 385148754900 Exp[2 Pi I 2/60] + -770297509800 Exp[2 Pi I 4/60] + -1488141221580 Exp[2 Pi I 5/60] + -770297509800 Exp[2 Pi I 6/60] + -6591313973790 Exp[2 Pi I 7/60] + -385148754900 Exp[2 Pi I 8/60] + -6591313973790 Exp[2 Pi I 9/60] + 129101854050 Exp[2 Pi I 10/60] + -6591313973790 Exp[2 Pi I 11/60] + 6591313973790 Exp[2 Pi I 13/60] + 770297509800 Exp[2 Pi I 14/60] + 6591313973790 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (3793919132380 + 1133417016160 Exp[2 Pi I/60] + 1557296850460 Exp[2 Pi I 2/60] + -5442193970720 Exp[2 Pi I 4/60] + 1528828668900 Exp[2 Pi I 5/60] + -5442193970720 Exp[2 Pi I 6/60] + 227781932560 Exp[2 Pi I 7/60] + -1557296850460 Exp[2 Pi I 8/60] + -1133417016160 Exp[2 Pi I 9/60] + 460141047860 Exp[2 Pi I 10/60] + -1133417016160 Exp[2 Pi I 11/60] + -227781932560 Exp[2 Pi I 13/60] + 5442193970720 Exp[2 Pi I 14/60] + -2859474439640 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-3308004455756 + 3716983863684 Exp[2 Pi I/60] + -2005517516184 Exp[2 Pi I 2/60] + 4011035032368 Exp[2 Pi I 4/60] + -5961084335388 Exp[2 Pi I 5/60] + 4011035032368 Exp[2 Pi I 6/60] + -3716983863684 Exp[2 Pi I 7/60] + 2005517516184 Exp[2 Pi I 8/60] + -3716983863684 Exp[2 Pi I 9/60] + 703030576612 Exp[2 Pi I 10/60] + -3716983863684 Exp[2 Pi I 11/60] + 3716983863684 Exp[2 Pi I 13/60] + -4011035032368 Exp[2 Pi I 14/60] + 3716983863684 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (271977620460 + 3015185540640 Exp[2 Pi I/60] + -622810822452 Exp[2 Pi I 2/60] + 1460157744864 Exp[2 Pi I 4/60] + -630255495324 Exp[2 Pi I 5/60] + 1460157744864 Exp[2 Pi I 6/60] + -363193194000 Exp[2 Pi I 7/60] + 622810822452 Exp[2 Pi I 8/60] + -3015185540640 Exp[2 Pi I 9/60] + 2019035422404 Exp[2 Pi I 10/60] + -3015185540640 Exp[2 Pi I 11/60] + 363193194000 Exp[2 Pi I 13/60] + -1460157744864 Exp[2 Pi I 14/60] + 1575570484488 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|"e" -> -3037220883060 Exp[2 Pi I/12], "m" -> 4|>,
                <|
                  "e" -> (29101715020 + 77640941840 Exp[2 Pi I/60] + -231262457860 Exp[2 Pi I 2/60] + 607191122720 Exp[2 Pi I 4/60] + -206481223900 Exp[2 Pi I 5/60] + 607191122720 Exp[2 Pi I 6/60] + -267974210560 Exp[2 Pi I 7/60] + 231262457860 Exp[2 Pi I 8/60] + -77640941840 Exp[2 Pi I 9/60] + 755135596740 Exp[2 Pi I 10/60] + -77640941840 Exp[2 Pi I 11/60] + 267974210560 Exp[2 Pi I 13/60] + -607191122720 Exp[2 Pi I 14/60] + 496496737240 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-134609737260 + 546943036500 Exp[2 Pi I/60] + -298652374440 Exp[2 Pi I 2/60] + 597304748880 Exp[2 Pi I 4/60] + -462350873340 Exp[2 Pi I 5/60] + 597304748880 Exp[2 Pi I 6/60] + -546943036500 Exp[2 Pi I 7/60] + 298652374440 Exp[2 Pi I 8/60] + -546943036500 Exp[2 Pi I 9/60] + 462695011620 Exp[2 Pi I 10/60] + -546943036500 Exp[2 Pi I 11/60] + 546943036500 Exp[2 Pi I 13/60] + -597304748880 Exp[2 Pi I 14/60] + 546943036500 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-204784924388 + 55745974256 Exp[2 Pi I/60] + -168651155636 Exp[2 Pi I 2/60] + 276326220832 Exp[2 Pi I 4/60] + -35512993020 Exp[2 Pi I 5/60] + 276326220832 Exp[2 Pi I 6/60] + 12386800256 Exp[2 Pi I 7/60] + 168651155636 Exp[2 Pi I 8/60] + -55745974256 Exp[2 Pi I 9/60] + 134593150484 Exp[2 Pi I 10/60] + -55745974256 Exp[2 Pi I 11/60] + -12386800256 Exp[2 Pi I 13/60] + -276326220832 Exp[2 Pi I 14/60] + 1625309336 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-20918741127 + -57130270173 Exp[2 Pi I/60] + -4518709222 Exp[2 Pi I 2/60] + 9037418444 Exp[2 Pi I 4/60] + 65251858980 Exp[2 Pi I 5/60] + 9037418444 Exp[2 Pi I 6/60] + 57130270173 Exp[2 Pi I 7/60] + 4518709222 Exp[2 Pi I 8/60] + 57130270173 Exp[2 Pi I 9/60] + -11881322683 Exp[2 Pi I 10/60] + 57130270173 Exp[2 Pi I 11/60] + -57130270173 Exp[2 Pi I 13/60] + -9037418444 Exp[2 Pi I 14/60] + -57130270173 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (24108579 + -55525976 Exp[2 Pi I/60] + 24108579 Exp[2 Pi I 2/60] + -24108579 Exp[2 Pi I 4/60] + -17444119 Exp[2 Pi I 5/60] + -24108579 Exp[2 Pi I 6/60] + 27762988 Exp[2 Pi I 7/60] + -24108579 Exp[2 Pi I 8/60] + 55525976 Exp[2 Pi I 9/60] + 82928604 Exp[2 Pi I 10/60] + 55525976 Exp[2 Pi I 11/60] + -27762988 Exp[2 Pi I 13/60] + 24108579 Exp[2 Pi I 14/60] + -72970095 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (434939192 + -243340640 Exp[2 Pi I 2/60] + -243340640 Exp[2 Pi I 4/60] + -213193260 Exp[2 Pi I 5/60] + -243340640 Exp[2 Pi I 6/60] + 401144940 Exp[2 Pi I 7/60] + 243340640 Exp[2 Pi I 8/60] + -95799276 Exp[2 Pi I 10/60] + -401144940 Exp[2 Pi I 13/60] + 243340640 Exp[2 Pi I 14/60] + 213193260 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-1684939860 + 1770114240 Exp[2 Pi I/60] + -1684939860 Exp[2 Pi I 2/60] + 1684939860 Exp[2 Pi I 4/60] + 1026359340 Exp[2 Pi I 5/60] + 1684939860 Exp[2 Pi I 6/60] + -885057120 Exp[2 Pi I 7/60] + 1684939860 Exp[2 Pi I 8/60] + -1770114240 Exp[2 Pi I 9/60] + -1183392900 Exp[2 Pi I 10/60] + -1770114240 Exp[2 Pi I 11/60] + 885057120 Exp[2 Pi I 13/60] + -1684939860 Exp[2 Pi I 14/60] + 2796473580 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-257888120 + 452258800 Exp[2 Pi I 2/60] + 452258800 Exp[2 Pi I 4/60] + 425999700 Exp[2 Pi I 5/60] + 452258800 Exp[2 Pi I 6/60] + -337472100 Exp[2 Pi I 7/60] + -452258800 Exp[2 Pi I 8/60] + -97185340 Exp[2 Pi I 10/60] + 337472100 Exp[2 Pi I 13/60] + -452258800 Exp[2 Pi I 14/60] + -425999700 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-2542012200 + 3965270400 Exp[2 Pi I/60] + -2542012200 Exp[2 Pi I 2/60] + 2542012200 Exp[2 Pi I 4/60] + 162325800 Exp[2 Pi I 5/60] + 2542012200 Exp[2 Pi I 6/60] + -1982635200 Exp[2 Pi I 7/60] + 2542012200 Exp[2 Pi I 8/60] + -3965270400 Exp[2 Pi I 9/60] + -1608685260 Exp[2 Pi I 10/60] + -3965270400 Exp[2 Pi I 11/60] + 1982635200 Exp[2 Pi I 13/60] + -2542012200 Exp[2 Pi I 14/60] + 4127596200 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (13503866376 + -7937193264 Exp[2 Pi I 2/60] + -7937193264 Exp[2 Pi I 4/60] + -8579991420 Exp[2 Pi I 5/60] + -7937193264 Exp[2 Pi I 6/60] + 12227555340 Exp[2 Pi I 7/60] + 7937193264 Exp[2 Pi I 8/60] + -2783336556 Exp[2 Pi I 10/60] + -12227555340 Exp[2 Pi I 13/60] + 7937193264 Exp[2 Pi I 14/60] + 8579991420 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (4510806300 + -10346752416 Exp[2 Pi I/60] + 4510806300 Exp[2 Pi I 2/60] + -4510806300 Exp[2 Pi I 4/60] + -831666836 Exp[2 Pi I 5/60] + -4510806300 Exp[2 Pi I 6/60] + 5173376208 Exp[2 Pi I 7/60] + -4510806300 Exp[2 Pi I 8/60] + 10346752416 Exp[2 Pi I 9/60] + 10022680668 Exp[2 Pi I 10/60] + 10346752416 Exp[2 Pi I 11/60] + -5173376208 Exp[2 Pi I 13/60] + 4510806300 Exp[2 Pi I 14/60] + -11178419252 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-7972644680 + 946774400 Exp[2 Pi I 2/60] + 946774400 Exp[2 Pi I 4/60] + 3222519300 Exp[2 Pi I 5/60] + 946774400 Exp[2 Pi I 6/60] + -4094590500 Exp[2 Pi I 7/60] + -946774400 Exp[2 Pi I 8/60] + 3512935140 Exp[2 Pi I 10/60] + 4094590500 Exp[2 Pi I 13/60] + -946774400 Exp[2 Pi I 14/60] + -3222519300 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (16735234230 + -16205389200 Exp[2 Pi I/60] + 16735234230 Exp[2 Pi I 2/60] + -16735234230 Exp[2 Pi I 4/60] + -4287833550 Exp[2 Pi I 5/60] + -16735234230 Exp[2 Pi I 6/60] + 8102694600 Exp[2 Pi I 7/60] + -16735234230 Exp[2 Pi I 8/60] + 16205389200 Exp[2 Pi I 9/60] + 2625093900 Exp[2 Pi I 10/60] + 16205389200 Exp[2 Pi I 11/60] + -8102694600 Exp[2 Pi I 13/60] + 16735234230 Exp[2 Pi I 14/60] + -20493222750 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (7972644680 + -946774400 Exp[2 Pi I 2/60] + -946774400 Exp[2 Pi I 4/60] + -3222519300 Exp[2 Pi I 5/60] + -946774400 Exp[2 Pi I 6/60] + 4094590500 Exp[2 Pi I 7/60] + 946774400 Exp[2 Pi I 8/60] + -3512935140 Exp[2 Pi I 10/60] + -4094590500 Exp[2 Pi I 13/60] + 946774400 Exp[2 Pi I 14/60] + 3222519300 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-18243405180 + 16791430656 Exp[2 Pi I/60] + -18243405180 Exp[2 Pi I 2/60] + 18243405180 Exp[2 Pi I 4/60] + 4701212516 Exp[2 Pi I 5/60] + 18243405180 Exp[2 Pi I 6/60] + -8395715328 Exp[2 Pi I 7/60] + 18243405180 Exp[2 Pi I 8/60] + -16791430656 Exp[2 Pi I 9/60] + -2885774892 Exp[2 Pi I 10/60] + -16791430656 Exp[2 Pi I 11/60] + 8395715328 Exp[2 Pi I 13/60] + -18243405180 Exp[2 Pi I 14/60] + 21492643172 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-13503866376 + 7937193264 Exp[2 Pi I 2/60] + 7937193264 Exp[2 Pi I 4/60] + 8579991420 Exp[2 Pi I 5/60] + 7937193264 Exp[2 Pi I 6/60] + -12227555340 Exp[2 Pi I 7/60] + -7937193264 Exp[2 Pi I 8/60] + 2783336556 Exp[2 Pi I 10/60] + 12227555340 Exp[2 Pi I 13/60] + -7937193264 Exp[2 Pi I 14/60] + -8579991420 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|"e" -> (838978140 + 838978140 Exp[2 Pi I/3]), "m" -> 4|>,
                <|
                  "e" -> (257888120 + -452258800 Exp[2 Pi I 2/60] + -452258800 Exp[2 Pi I 4/60] + -425999700 Exp[2 Pi I 5/60] + -452258800 Exp[2 Pi I 6/60] + 337472100 Exp[2 Pi I 7/60] + 452258800 Exp[2 Pi I 8/60] + 97185340 Exp[2 Pi I 10/60] + -337472100 Exp[2 Pi I 13/60] + 452258800 Exp[2 Pi I 14/60] + 425999700 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-3997203660 + 5350952160 Exp[2 Pi I/60] + -3997203660 Exp[2 Pi I 2/60] + 3997203660 Exp[2 Pi I 4/60] + 1202857860 Exp[2 Pi I 5/60] + 3997203660 Exp[2 Pi I 6/60] + -2675476080 Exp[2 Pi I 7/60] + 3997203660 Exp[2 Pi I 8/60] + -5350952160 Exp[2 Pi I 9/60] + -2801270700 Exp[2 Pi I 10/60] + -5350952160 Exp[2 Pi I 11/60] + 2675476080 Exp[2 Pi I 13/60] + -3997203660 Exp[2 Pi I 14/60] + 6553810020 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-434939192 + 243340640 Exp[2 Pi I 2/60] + 243340640 Exp[2 Pi I 4/60] + 213193260 Exp[2 Pi I 5/60] + 243340640 Exp[2 Pi I 6/60] + -401144940 Exp[2 Pi I 7/60] + -243340640 Exp[2 Pi I 8/60] + 95799276 Exp[2 Pi I 10/60] + 401144940 Exp[2 Pi I 13/60] + -243340640 Exp[2 Pi I 14/60] + -213193260 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-242465841 + 243835496 Exp[2 Pi I/60] + -242465841 Exp[2 Pi I 2/60] + 242465841 Exp[2 Pi I 4/60] + 80913469 Exp[2 Pi I 5/60] + 242465841 Exp[2 Pi I 6/60] + -121917748 Exp[2 Pi I 7/60] + 242465841 Exp[2 Pi I 8/60] + -243835496 Exp[2 Pi I 9/60] + -111473016 Exp[2 Pi I 10/60] + -243835496 Exp[2 Pi I 11/60] + 121917748 Exp[2 Pi I 13/60] + -242465841 Exp[2 Pi I 14/60] + 324748965 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (768 + -1664 Exp[2 Pi I/60] + 1024 Exp[2 Pi I 2/60] + -512 Exp[2 Pi I 4/60] + -512 Exp[2 Pi I 6/60] + -1024 Exp[2 Pi I 8/60] + 1664 Exp[2 Pi I 9/60] + -512 Exp[2 Pi I 10/60] + 1664 Exp[2 Pi I 11/60] + 512 Exp[2 Pi I 14/60] + -1995 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-9258 + 448 Exp[2 Pi I/60] + -128 Exp[2 Pi I 2/60] + 96 Exp[2 Pi I 4/60] + 5376 Exp[2 Pi I 5/60] + 96 Exp[2 Pi I 6/60] + -128 Exp[2 Pi I 7/60] + 128 Exp[2 Pi I 8/60] + -448 Exp[2 Pi I 9/60] + 5504 Exp[2 Pi I 10/60] + -448 Exp[2 Pi I 11/60] + 128 Exp[2 Pi I 13/60] + -96 Exp[2 Pi I 14/60] + -13686 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-9600 + 11220 Exp[2 Pi I/60] + -11220 Exp[2 Pi I 9/60] + 19200 Exp[2 Pi I 10/60] + -11220 Exp[2 Pi I 11/60] + -25590 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-490 + 26600 Exp[2 Pi I/60] + -4480 Exp[2 Pi I 2/60] + 16520 Exp[2 Pi I 4/60] + -8960 Exp[2 Pi I 5/60] + 16520 Exp[2 Pi I 6/60] + 4480 Exp[2 Pi I 7/60] + 4480 Exp[2 Pi I 8/60] + -26600 Exp[2 Pi I 9/60] + 13440 Exp[2 Pi I 10/60] + -26600 Exp[2 Pi I 11/60] + -4480 Exp[2 Pi I 13/60] + -16520 Exp[2 Pi I 14/60] + -4130 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|"e" -> 40950 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-306306 + 98280 Exp[2 Pi I/60] + -34944 Exp[2 Pi I 2/60] + 50232 Exp[2 Pi I 4/60] + 69888 Exp[2 Pi I 5/60] + 50232 Exp[2 Pi I 6/60] + -34944 Exp[2 Pi I 7/60] + 34944 Exp[2 Pi I 8/60] + -98280 Exp[2 Pi I 9/60] + 104832 Exp[2 Pi I 10/60] + -98280 Exp[2 Pi I 11/60] + 34944 Exp[2 Pi I 13/60] + -50232 Exp[2 Pi I 14/60] + -40950 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-58240 + -28028 Exp[2 Pi I/60] + 28028 Exp[2 Pi I 9/60] + 116480 Exp[2 Pi I 10/60] + 28028 Exp[2 Pi I 11/60] + -203294 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-12610 + 57200 Exp[2 Pi I/60] + -91520 Exp[2 Pi I 2/60] + -148720 Exp[2 Pi I 4/60] + 149760 Exp[2 Pi I 5/60] + -148720 Exp[2 Pi I 6/60] + 91520 Exp[2 Pi I 7/60] + 91520 Exp[2 Pi I 8/60] + -57200 Exp[2 Pi I 9/60] + -58240 Exp[2 Pi I 10/60] + -57200 Exp[2 Pi I 11/60] + -91520 Exp[2 Pi I 13/60] + 148720 Exp[2 Pi I 14/60] + 175630 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-20670 + 148720 Exp[2 Pi I/60] + -91520 Exp[2 Pi I 2/60] + 240240 Exp[2 Pi I 4/60] + -149760 Exp[2 Pi I 5/60] + 240240 Exp[2 Pi I 6/60] + -91520 Exp[2 Pi I 7/60] + 91520 Exp[2 Pi I 8/60] + -148720 Exp[2 Pi I 9/60] + -58240 Exp[2 Pi I 10/60] + -148720 Exp[2 Pi I 11/60] + 91520 Exp[2 Pi I 13/60] + -240240 Exp[2 Pi I 14/60] + 416910 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (58240 + 28028 Exp[2 Pi I/60] + -28028 Exp[2 Pi I 9/60] + -116480 Exp[2 Pi I 10/60] + -28028 Exp[2 Pi I 11/60] + 203294 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (166530 + 63336 Exp[2 Pi I/60] + -34944 Exp[2 Pi I 2/60] + -15288 Exp[2 Pi I 4/60] + -69888 Exp[2 Pi I 5/60] + -15288 Exp[2 Pi I 6/60] + 34944 Exp[2 Pi I 7/60] + 34944 Exp[2 Pi I 8/60] + -63336 Exp[2 Pi I 9/60] + 104832 Exp[2 Pi I 10/60] + -63336 Exp[2 Pi I 11/60] + -34944 Exp[2 Pi I 13/60] + 15288 Exp[2 Pi I 14/60] + -6006 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|"e" -> -40950 Exp[2 Pi I/4], "m" -> 4|>,
                <|
                  "e" -> (-17430 + 31080 Exp[2 Pi I/60] + -4480 Exp[2 Pi I 2/60] + -12040 Exp[2 Pi I 4/60] + 8960 Exp[2 Pi I 5/60] + -12040 Exp[2 Pi I 6/60] + -4480 Exp[2 Pi I 7/60] + 4480 Exp[2 Pi I 8/60] + -31080 Exp[2 Pi I 9/60] + 13440 Exp[2 Pi I 10/60] + -31080 Exp[2 Pi I 11/60] + 4480 Exp[2 Pi I 13/60] + 12040 Exp[2 Pi I 14/60] + -8610 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (9600 + -11220 Exp[2 Pi I/60] + 11220 Exp[2 Pi I 9/60] + -19200 Exp[2 Pi I 10/60] + 11220 Exp[2 Pi I 11/60] + 25590 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (3626 + 320 Exp[2 Pi I/60] + -128 Exp[2 Pi I 2/60] + 32 Exp[2 Pi I 4/60] + -5376 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 6/60] + 128 Exp[2 Pi I 7/60] + 128 Exp[2 Pi I 8/60] + -320 Exp[2 Pi I 9/60] + 5504 Exp[2 Pi I 10/60] + -320 Exp[2 Pi I 11/60] + -128 Exp[2 Pi I 13/60] + -32 Exp[2 Pi I 14/60] + -8438 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-768 + 1664 Exp[2 Pi I/60] + -1024 Exp[2 Pi I 2/60] + 512 Exp[2 Pi I 4/60] + 512 Exp[2 Pi I 6/60] + 1024 Exp[2 Pi I 8/60] + -1664 Exp[2 Pi I 9/60] + 512 Exp[2 Pi I 10/60] + -1664 Exp[2 Pi I 11/60] + -512 Exp[2 Pi I 14/60] + 1995 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-111473016 + -121917748 Exp[2 Pi I/60] + 242465841 Exp[2 Pi I 2/60] + 80913469 Exp[2 Pi I 5/60] + -121917748 Exp[2 Pi I 7/60] + -242465841 Exp[2 Pi I 8/60] + 121917748 Exp[2 Pi I 9/60] + 111473016 Exp[2 Pi I 10/60] + 121917748 Exp[2 Pi I 11/60] + 121917748 Exp[2 Pi I 13/60] + -283744686 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (582480556 + -401144940 Exp[2 Pi I/60] + 243340640 Exp[2 Pi I 2/60] + -486681280 Exp[2 Pi I 4/60] + -213193260 Exp[2 Pi I 5/60] + -486681280 Exp[2 Pi I 6/60] + 401144940 Exp[2 Pi I 7/60] + -243340640 Exp[2 Pi I 8/60] + 401144940 Exp[2 Pi I 9/60] + 95799276 Exp[2 Pi I 10/60] + 401144940 Exp[2 Pi I 11/60] + -401144940 Exp[2 Pi I 13/60] + 486681280 Exp[2 Pi I 14/60] + -401144940 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-2801270700 + -2675476080 Exp[2 Pi I/60] + 3997203660 Exp[2 Pi I 2/60] + 1202857860 Exp[2 Pi I 5/60] + -2675476080 Exp[2 Pi I 7/60] + -3997203660 Exp[2 Pi I 8/60] + 2675476080 Exp[2 Pi I 9/60] + 2801270700 Exp[2 Pi I 10/60] + 2675476080 Exp[2 Pi I 11/60] + 2675476080 Exp[2 Pi I 13/60] + -5081191800 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-807332260 + 337472100 Exp[2 Pi I/60] + -452258800 Exp[2 Pi I 2/60] + 904517600 Exp[2 Pi I 4/60] + 425999700 Exp[2 Pi I 5/60] + 904517600 Exp[2 Pi I 6/60] + -337472100 Exp[2 Pi I 7/60] + 452258800 Exp[2 Pi I 8/60] + -337472100 Exp[2 Pi I 9/60] + 97185340 Exp[2 Pi I 10/60] + -337472100 Exp[2 Pi I 11/60] + 337472100 Exp[2 Pi I 13/60] + -904517600 Exp[2 Pi I 14/60] + 337472100 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|"e" -> -838978140 Exp[2 Pi I/3], "m" -> -4|>,
                <|
                  "e" -> (18657723084 + -12227555340 Exp[2 Pi I/60] + 7937193264 Exp[2 Pi I 2/60] + -15874386528 Exp[2 Pi I 4/60] + -8579991420 Exp[2 Pi I 5/60] + -15874386528 Exp[2 Pi I 6/60] + 12227555340 Exp[2 Pi I 7/60] + -7937193264 Exp[2 Pi I 8/60] + 12227555340 Exp[2 Pi I 9/60] + 2783336556 Exp[2 Pi I 10/60] + 12227555340 Exp[2 Pi I 11/60] + -12227555340 Exp[2 Pi I 13/60] + 15874386528 Exp[2 Pi I 14/60] + -12227555340 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-2885774892 + -8395715328 Exp[2 Pi I/60] + 18243405180 Exp[2 Pi I 2/60] + 4701212516 Exp[2 Pi I 5/60] + -8395715328 Exp[2 Pi I 7/60] + -18243405180 Exp[2 Pi I 8/60] + 8395715328 Exp[2 Pi I 9/60] + 2885774892 Exp[2 Pi I 10/60] + 8395715328 Exp[2 Pi I 11/60] + 8395715328 Exp[2 Pi I 13/60] + -17798140360 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-5406483940 + 4094590500 Exp[2 Pi I/60] + -946774400 Exp[2 Pi I 2/60] + 1893548800 Exp[2 Pi I 4/60] + 3222519300 Exp[2 Pi I 5/60] + 1893548800 Exp[2 Pi I 6/60] + -4094590500 Exp[2 Pi I 7/60] + 946774400 Exp[2 Pi I 8/60] + -4094590500 Exp[2 Pi I 9/60] + -3512935140 Exp[2 Pi I 10/60] + -4094590500 Exp[2 Pi I 11/60] + 4094590500 Exp[2 Pi I 13/60] + -1893548800 Exp[2 Pi I 14/60] + 4094590500 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (2625093900 + 8102694600 Exp[2 Pi I/60] + -16735234230 Exp[2 Pi I 2/60] + -4287833550 Exp[2 Pi I 5/60] + 8102694600 Exp[2 Pi I 7/60] + 16735234230 Exp[2 Pi I 8/60] + -8102694600 Exp[2 Pi I 9/60] + -2625093900 Exp[2 Pi I 10/60] + -8102694600 Exp[2 Pi I 11/60] + -8102694600 Exp[2 Pi I 13/60] + 16678361700 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (5406483940 + -4094590500 Exp[2 Pi I/60] + 946774400 Exp[2 Pi I 2/60] + -1893548800 Exp[2 Pi I 4/60] + -3222519300 Exp[2 Pi I 5/60] + -1893548800 Exp[2 Pi I 6/60] + 4094590500 Exp[2 Pi I 7/60] + -946774400 Exp[2 Pi I 8/60] + 4094590500 Exp[2 Pi I 9/60] + 3512935140 Exp[2 Pi I 10/60] + 4094590500 Exp[2 Pi I 11/60] + -4094590500 Exp[2 Pi I 13/60] + 1893548800 Exp[2 Pi I 14/60] + -4094590500 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (10022680668 + 5173376208 Exp[2 Pi I/60] + -4510806300 Exp[2 Pi I 2/60] + -831666836 Exp[2 Pi I 5/60] + 5173376208 Exp[2 Pi I 7/60] + 4510806300 Exp[2 Pi I 8/60] + -5173376208 Exp[2 Pi I 9/60] + -10022680668 Exp[2 Pi I 10/60] + -5173376208 Exp[2 Pi I 11/60] + -5173376208 Exp[2 Pi I 13/60] + 6836709880 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-18657723084 + 12227555340 Exp[2 Pi I/60] + -7937193264 Exp[2 Pi I 2/60] + 15874386528 Exp[2 Pi I 4/60] + 8579991420 Exp[2 Pi I 5/60] + 15874386528 Exp[2 Pi I 6/60] + -12227555340 Exp[2 Pi I 7/60] + 7937193264 Exp[2 Pi I 8/60] + -12227555340 Exp[2 Pi I 9/60] + -2783336556 Exp[2 Pi I 10/60] + -12227555340 Exp[2 Pi I 11/60] + 12227555340 Exp[2 Pi I 13/60] + -15874386528 Exp[2 Pi I 14/60] + 12227555340 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-1608685260 + -1982635200 Exp[2 Pi I/60] + 2542012200 Exp[2 Pi I 2/60] + 162325800 Exp[2 Pi I 5/60] + -1982635200 Exp[2 Pi I 7/60] + -2542012200 Exp[2 Pi I 8/60] + 1982635200 Exp[2 Pi I 9/60] + 1608685260 Exp[2 Pi I 10/60] + 1982635200 Exp[2 Pi I 11/60] + 1982635200 Exp[2 Pi I 13/60] + -2307286800 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (807332260 + -337472100 Exp[2 Pi I/60] + 452258800 Exp[2 Pi I 2/60] + -904517600 Exp[2 Pi I 4/60] + -425999700 Exp[2 Pi I 5/60] + -904517600 Exp[2 Pi I 6/60] + 337472100 Exp[2 Pi I 7/60] + -452258800 Exp[2 Pi I 8/60] + 337472100 Exp[2 Pi I 9/60] + -97185340 Exp[2 Pi I 10/60] + 337472100 Exp[2 Pi I 11/60] + -337472100 Exp[2 Pi I 13/60] + 904517600 Exp[2 Pi I 14/60] + -337472100 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-1183392900 + -885057120 Exp[2 Pi I/60] + 1684939860 Exp[2 Pi I 2/60] + 1026359340 Exp[2 Pi I 5/60] + -885057120 Exp[2 Pi I 7/60] + -1684939860 Exp[2 Pi I 8/60] + 885057120 Exp[2 Pi I 9/60] + 1183392900 Exp[2 Pi I 10/60] + 885057120 Exp[2 Pi I 11/60] + 885057120 Exp[2 Pi I 13/60] + -2937775800 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-582480556 + 401144940 Exp[2 Pi I/60] + -243340640 Exp[2 Pi I 2/60] + 486681280 Exp[2 Pi I 4/60] + 213193260 Exp[2 Pi I 5/60] + 486681280 Exp[2 Pi I 6/60] + -401144940 Exp[2 Pi I 7/60] + 243340640 Exp[2 Pi I 8/60] + -401144940 Exp[2 Pi I 9/60] + -95799276 Exp[2 Pi I 10/60] + -401144940 Exp[2 Pi I 11/60] + 401144940 Exp[2 Pi I 13/60] + -486681280 Exp[2 Pi I 14/60] + 401144940 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (82928604 + 27762988 Exp[2 Pi I/60] + -24108579 Exp[2 Pi I 2/60] + -17444119 Exp[2 Pi I 5/60] + 27762988 Exp[2 Pi I 7/60] + 24108579 Exp[2 Pi I 8/60] + -27762988 Exp[2 Pi I 9/60] + -82928604 Exp[2 Pi I 10/60] + -27762988 Exp[2 Pi I 11/60] + -27762988 Exp[2 Pi I 13/60] + 62651226 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-28281354588 + 4518709222 Exp[2 Pi I 2/60] + 4518709222 Exp[2 Pi I 4/60] + 65251858980 Exp[2 Pi I 5/60] + 4518709222 Exp[2 Pi I 6/60] + 57130270173 Exp[2 Pi I 7/60] + -4518709222 Exp[2 Pi I 8/60] + 11881322683 Exp[2 Pi I 10/60] + -57130270173 Exp[2 Pi I 13/60] + -4518709222 Exp[2 Pi I 14/60] + -65251858980 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-98459381732 + 68132774512 Exp[2 Pi I/60] + -168651155636 Exp[2 Pi I 2/60] + -107675065196 Exp[2 Pi I 4/60] + 35512993020 Exp[2 Pi I 5/60] + -107675065196 Exp[2 Pi I 6/60] + -12386800256 Exp[2 Pi I 7/60] + 168651155636 Exp[2 Pi I 8/60] + -68132774512 Exp[2 Pi I 9/60] + 134593150484 Exp[2 Pi I 10/60] + -68132774512 Exp[2 Pi I 11/60] + 12386800256 Exp[2 Pi I 13/60] + 107675065196 Exp[2 Pi I 14/60] + -21500883428 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (626737648800 + 298652374440 Exp[2 Pi I 2/60] + 298652374440 Exp[2 Pi I 4/60] + -462350873340 Exp[2 Pi I 5/60] + 298652374440 Exp[2 Pi I 6/60] + -546943036500 Exp[2 Pi I 7/60] + -298652374440 Exp[2 Pi I 8/60] + -462695011620 Exp[2 Pi I 10/60] + 546943036500 Exp[2 Pi I 13/60] + -298652374440 Exp[2 Pi I 14/60] + 462350873340 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-1015499769620 + -190333268720 Exp[2 Pi I/60] + -231262457860 Exp[2 Pi I 2/60] + -375928664860 Exp[2 Pi I 4/60] + 206481223900 Exp[2 Pi I 5/60] + -375928664860 Exp[2 Pi I 6/60] + 267974210560 Exp[2 Pi I 7/60] + 231262457860 Exp[2 Pi I 8/60] + 190333268720 Exp[2 Pi I 9/60] + 755135596740 Exp[2 Pi I 10/60] + 190333268720 Exp[2 Pi I 11/60] + -267974210560 Exp[2 Pi I 13/60] + 375928664860 Exp[2 Pi I 14/60] + 22041302780 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-3037220883060 Exp[2 Pi I/12] + 3037220883060 Exp[2 Pi I 3/12]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-2913823865316 + 2651992346640 Exp[2 Pi I/60] + -622810822452 Exp[2 Pi I 2/60] + -837346922412 Exp[2 Pi I 4/60] + 630255495324 Exp[2 Pi I 5/60] + -837346922412 Exp[2 Pi I 6/60] + 363193194000 Exp[2 Pi I 7/60] + 622810822452 Exp[2 Pi I 8/60] + -2651992346640 Exp[2 Pi I 9/60] + 2019035422404 Exp[2 Pi I 10/60] + -2651992346640 Exp[2 Pi I 11/60] + -363193194000 Exp[2 Pi I 13/60] + 837346922412 Exp[2 Pi I 14/60] + 582121795164 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-599456362960 + 2005517516184 Exp[2 Pi I 2/60] + 2005517516184 Exp[2 Pi I 4/60] + -5961084335388 Exp[2 Pi I 5/60] + 2005517516184 Exp[2 Pi I 6/60] + -3716983863684 Exp[2 Pi I 7/60] + -2005517516184 Exp[2 Pi I 8/60] + -703030576612 Exp[2 Pi I 10/60] + 3716983863684 Exp[2 Pi I 13/60] + -2005517516184 Exp[2 Pi I 14/60] + 5961084335388 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-2696763329780 + 1361198948720 Exp[2 Pi I/60] + 1557296850460 Exp[2 Pi I 2/60] + 3884897120260 Exp[2 Pi I 4/60] + -1528828668900 Exp[2 Pi I 5/60] + 3884897120260 Exp[2 Pi I 6/60] + -227781932560 Exp[2 Pi I 7/60] + -1557296850460 Exp[2 Pi I 8/60] + -1361198948720 Exp[2 Pi I 9/60] + 460141047860 Exp[2 Pi I 10/60] + -1361198948720 Exp[2 Pi I 11/60] + 227781932560 Exp[2 Pi I 13/60] + -3884897120260 Exp[2 Pi I 14/60] + -1102863838180 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (643352463000 + -385148754900 Exp[2 Pi I 2/60] + -385148754900 Exp[2 Pi I 4/60] + -1488141221580 Exp[2 Pi I 5/60] + -385148754900 Exp[2 Pi I 6/60] + -6591313973790 Exp[2 Pi I 7/60] + 385148754900 Exp[2 Pi I 8/60] + -129101854050 Exp[2 Pi I 10/60] + 6591313973790 Exp[2 Pi I 13/60] + 385148754900 Exp[2 Pi I 14/60] + 1488141221580 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-369163059980 + -1361198948720 Exp[2 Pi I/60] + 3884897120260 Exp[2 Pi I 2/60] + 1557296850460 Exp[2 Pi I 4/60] + 2464062786900 Exp[2 Pi I 5/60] + 1557296850460 Exp[2 Pi I 6/60] + 1133417016160 Exp[2 Pi I 7/60] + -3884897120260 Exp[2 Pi I 8/60] + 1361198948720 Exp[2 Pi I 9/60] + -1648274838340 Exp[2 Pi I 10/60] + 1361198948720 Exp[2 Pi I 11/60] + -1133417016160 Exp[2 Pi I 13/60] + -1557296850460 Exp[2 Pi I 14/60] + 167629720180 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-622026641600 + -151160451624 Exp[2 Pi I 2/60] + -151160451624 Exp[2 Pi I 4/60] + -4330833811668 Exp[2 Pi I 5/60] + -151160451624 Exp[2 Pi I 6/60] + -2942557152444 Exp[2 Pi I 7/60] + 151160451624 Exp[2 Pi I 8/60] + 386593546612 Exp[2 Pi I 10/60] + 2942557152444 Exp[2 Pi I 13/60] + 151160451624 Exp[2 Pi I 14/60] + 4330833811668 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-3128359965276 + -2651992346640 Exp[2 Pi I/60] + -837346922412 Exp[2 Pi I 2/60] + -622810822452 Exp[2 Pi I 4/60] + 2069870551476 Exp[2 Pi I 5/60] + -622810822452 Exp[2 Pi I 6/60] + 3015185540640 Exp[2 Pi I 7/60] + 837346922412 Exp[2 Pi I 8/60] + 2651992346640 Exp[2 Pi I 9/60] + 1732135365324 Exp[2 Pi I 10/60] + 2651992346640 Exp[2 Pi I 11/60] + -3015185540640 Exp[2 Pi I 13/60] + 622810822452 Exp[2 Pi I 14/60] + -3282247841964 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (133685697600 + 584449866000 Exp[2 Pi I 2/60] + 584449866000 Exp[2 Pi I 4/60] + -3004059736860 Exp[2 Pi I 5/60] + 584449866000 Exp[2 Pi I 6/60] + 350879747400 Exp[2 Pi I 7/60] + -584449866000 Exp[2 Pi I 8/60] + -359067781800 Exp[2 Pi I 10/60] + -350879747400 Exp[2 Pi I 13/60] + -584449866000 Exp[2 Pi I 14/60] + 3004059736860 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-1160165976620 + 190333268720 Exp[2 Pi I/60] + -375928664860 Exp[2 Pi I 2/60] + -231262457860 Exp[2 Pi I 4/60] + -212374571500 Exp[2 Pi I 5/60] + -231262457860 Exp[2 Pi I 6/60] + 77640941840 Exp[2 Pi I 7/60] + 375928664860 Exp[2 Pi I 8/60] + -190333268720 Exp[2 Pi I 9/60] + 636292837740 Exp[2 Pi I 10/60] + -190333268720 Exp[2 Pi I 11/60] + -77640941840 Exp[2 Pi I 13/60] + 231262457860 Exp[2 Pi I 14/60] + -16147955180 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (57834985200 + -82699689240 Exp[2 Pi I 2/60] + -82699689240 Exp[2 Pi I 4/60] + -335766757140 Exp[2 Pi I 5/60] + -82699689240 Exp[2 Pi I 6/60] + -364254993900 Exp[2 Pi I 7/60] + 82699689240 Exp[2 Pi I 8/60] + 12432352020 Exp[2 Pi I 10/60] + 364254993900 Exp[2 Pi I 13/60] + 82699689240 Exp[2 Pi I 14/60] + 335766757140 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-37483291292 + -68132774512 Exp[2 Pi I/60] + -107675065196 Exp[2 Pi I 2/60] + -168651155636 Exp[2 Pi I 4/60] + 89633657940 Exp[2 Pi I 5/60] + -168651155636 Exp[2 Pi I 6/60] + 55745974256 Exp[2 Pi I 7/60] + 107675065196 Exp[2 Pi I 8/60] + 68132774512 Exp[2 Pi I 9/60] + 71541296444 Exp[2 Pi I 10/60] + 68132774512 Exp[2 Pi I 11/60] + -55745974256 Exp[2 Pi I 13/60] + 168651155636 Exp[2 Pi I 14/60] + -103645767532 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (16326921348 + -7584880162 Exp[2 Pi I 2/60] + -7584880162 Exp[2 Pi I 4/60] + 50585400120 Exp[2 Pi I 5/60] + -7584880162 Exp[2 Pi I 6/60] + 38876410233 Exp[2 Pi I 7/60] + 7584880162 Exp[2 Pi I 8/60] + -4371020593 Exp[2 Pi I 10/60] + -38876410233 Exp[2 Pi I 13/60] + 7584880162 Exp[2 Pi I 14/60] + -50585400120 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (8 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]), "m" -> -9|>,
                <|
                  "e" -> (-72 Exp[2 Pi I 3/20] + -153 Exp[2 Pi I 5/20] + -72 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> 180 Exp[2 Pi I/4], "m" -> -5|>,
                <|"e" -> -1092 Exp[2 Pi I/4], "m" -> -3|>,
                <|
                  "e" -> (-1872 Exp[2 Pi I 3/20] + -1170 Exp[2 Pi I 5/20] + -1872 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (1872 Exp[2 Pi I 3/20] + 1170 Exp[2 Pi I 5/20] + 1872 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> 1092 Exp[2 Pi I/4], "m" -> 3|>,
                <|"e" -> -180 Exp[2 Pi I/4], "m" -> 5|>,
                <|
                  "e" -> (72 Exp[2 Pi I 3/20] + 153 Exp[2 Pi I 5/20] + 72 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-8 Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-9 + -8 Exp[2 Pi I 2/5] + -8 Exp[2 Pi I 3/5]), "m" -> -9|>,
                <|"e" -> (-225 + -72 Exp[2 Pi I 2/5] + -72 Exp[2 Pi I 3/5]), "m" -> -7|>,
                <|"e" -> -180, "m" -> -5|>,
                <|"e" -> -1092, "m" -> -3|>,
                <|"e" -> (3042 + 1872 Exp[2 Pi I 2/5] + 1872 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (3042 + 1872 Exp[2 Pi I 2/5] + 1872 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> -1092, "m" -> 3|>,
                <|"e" -> -180, "m" -> 5|>,
                <|"e" -> (-225 + -72 Exp[2 Pi I 2/5] + -72 Exp[2 Pi I 3/5]), "m" -> 7|>,
                <|"e" -> (-9 + -8 Exp[2 Pi I 2/5] + -8 Exp[2 Pi I 3/5]), "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-18 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 5/20] + -18 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|"e" -> -24 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-504 Exp[2 Pi I 3/20] + 252 Exp[2 Pi I 5/20] + -504 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|"e" -> -936 Exp[2 Pi I/4], "m" -> -2|>,
                <|
                  "e" -> (1300 Exp[2 Pi I 3/20] + -650 Exp[2 Pi I 5/20] + 1300 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|"e" -> -936 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (-504 Exp[2 Pi I 3/20] + 252 Exp[2 Pi I 5/20] + -504 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|"e" -> -24 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (-18 Exp[2 Pi I 3/20] + 9 Exp[2 Pi I 5/20] + -18 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (4 Exp[2 Pi I 3/20] + 3 Exp[2 Pi I 5/20] + 4 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (44 Exp[2 Pi I 3/20] + 37 Exp[2 Pi I 5/20] + 44 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> -180 Exp[2 Pi I/4], "m" -> -5|>,
                <|
                  "e" -> (-224 Exp[2 Pi I 3/20] + -476 Exp[2 Pi I 5/20] + -224 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-440 Exp[2 Pi I 3/20] + 506 Exp[2 Pi I 5/20] + -440 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (440 Exp[2 Pi I 3/20] + -506 Exp[2 Pi I 5/20] + 440 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (224 Exp[2 Pi I 3/20] + 476 Exp[2 Pi I 5/20] + 224 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 180 Exp[2 Pi I/4], "m" -> 5|>,
                <|
                  "e" -> (-44 Exp[2 Pi I 3/20] + -37 Exp[2 Pi I 5/20] + -44 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-4 Exp[2 Pi I 3/20] + -3 Exp[2 Pi I 5/20] + -4 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-7 + -4 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]), "m" -> -9|>,
                <|"e" -> (81 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> -7|>,
                <|"e" -> 180, "m" -> -5|>,
                <|"e" -> (-700 + -224 Exp[2 Pi I 2/5] + -224 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> (-66 + 440 Exp[2 Pi I 2/5] + 440 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (-66 + 440 Exp[2 Pi I 2/5] + 440 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> (-700 + -224 Exp[2 Pi I 2/5] + -224 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> 180, "m" -> 5|>,
                <|"e" -> (81 + 44 Exp[2 Pi I 2/5] + 44 Exp[2 Pi I 3/5]), "m" -> 7|>,
                <|"e" -> (-7 + -4 Exp[2 Pi I 2/5] + -4 Exp[2 Pi I 3/5]), "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> -8|>,
                <|
                  "e" -> (-112 Exp[2 Pi I 3/20] + 56 Exp[2 Pi I 5/20] + -112 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|"e" -> 700 Exp[2 Pi I/4], "m" -> -4|>,
                <|
                  "e" -> (-528 Exp[2 Pi I 3/20] + 264 Exp[2 Pi I 5/20] + -528 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|"e" -> 550 Exp[2 Pi I/4], "m" -> 0|>,
                <|
                  "e" -> (-528 Exp[2 Pi I 3/20] + 264 Exp[2 Pi I 5/20] + -528 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|"e" -> 700 Exp[2 Pi I/4], "m" -> 4|>,
                <|
                  "e" -> (-112 Exp[2 Pi I 3/20] + 56 Exp[2 Pi I 5/20] + -112 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> 8|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (145 + 63 Exp[2 Pi I/20] + 80 Exp[2 Pi I 2/20] + 19 Exp[2 Pi I 3/20] + 145 Exp[2 Pi I 4/20] + 44 Exp[2 Pi I 5/20] + -22 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (447 + 471 Exp[2 Pi I/20] + 234 Exp[2 Pi I 2/20] + 327 Exp[2 Pi I 3/20] + 447 Exp[2 Pi I 4/20] + 144 Exp[2 Pi I 5/20] + -72 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-1000 + -4096 Exp[2 Pi I/20] + 500 Exp[2 Pi I 2/20] + -496 Exp[2 Pi I 3/20] + -1000 Exp[2 Pi I 4/20] + -3600 Exp[2 Pi I 5/20] + 1800 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-1440 + -10512 Exp[2 Pi I/20] + 3540 Exp[2 Pi I 2/20] + -1896 Exp[2 Pi I 3/20] + -1440 Exp[2 Pi I 4/20] + -8616 Exp[2 Pi I 5/20] + 4308 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (480 Exp[2 Pi I/20] + 10020 Exp[2 Pi I 2/20] + -960 Exp[2 Pi I 3/20] + 1440 Exp[2 Pi I 5/20] + -720 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (11536 + 13952 Exp[2 Pi I/20] + 17972 Exp[2 Pi I 2/20] + -2152 Exp[2 Pi I 3/20] + 11536 Exp[2 Pi I 4/20] + 16104 Exp[2 Pi I 5/20] + -8052 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-5256 + 12288 Exp[2 Pi I/20] + 2628 Exp[2 Pi I 2/20] + -8208 Exp[2 Pi I 3/20] + -5256 Exp[2 Pi I 4/20] + 20496 Exp[2 Pi I 5/20] + -10248 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1914 + -29898 Exp[2 Pi I/20] + 6468 Exp[2 Pi I 2/20] + -6138 Exp[2 Pi I 3/20] + 1914 Exp[2 Pi I 4/20] + -23760 Exp[2 Pi I 5/20] + 11880 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-9152 Exp[2 Pi I/20] + 4180 Exp[2 Pi I 2/20] + 18304 Exp[2 Pi I 3/20] + -27456 Exp[2 Pi I 5/20] + 13728 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-8778 + -16170 Exp[2 Pi I/20] + 5544 Exp[2 Pi I 2/20] + -2706 Exp[2 Pi I 3/20] + -8778 Exp[2 Pi I 4/20] + -13464 Exp[2 Pi I 5/20] + 6732 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-13368 + -12288 Exp[2 Pi I/20] + 6684 Exp[2 Pi I 2/20] + -20496 Exp[2 Pi I 3/20] + -13368 Exp[2 Pi I 4/20] + 8208 Exp[2 Pi I 5/20] + -4104 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-25368 + -5496 Exp[2 Pi I/20] + -4036 Exp[2 Pi I 2/20] + -4960 Exp[2 Pi I 3/20] + -25368 Exp[2 Pi I 4/20] + -536 Exp[2 Pi I 5/20] + 268 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (480 Exp[2 Pi I/20] + -8340 Exp[2 Pi I 2/20] + -960 Exp[2 Pi I 3/20] + 1440 Exp[2 Pi I 5/20] + -720 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-4440 + -1608 Exp[2 Pi I/20] + 3180 Exp[2 Pi I 2/20] + -384 Exp[2 Pi I 3/20] + -4440 Exp[2 Pi I 4/20] + -1224 Exp[2 Pi I 5/20] + 612 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (1704 + 4096 Exp[2 Pi I/20] + -852 Exp[2 Pi I 2/20] + 3600 Exp[2 Pi I 3/20] + 1704 Exp[2 Pi I 4/20] + 496 Exp[2 Pi I 5/20] + -248 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (429 + 531 Exp[2 Pi I/20] + 348 Exp[2 Pi I 2/20] + -81 Exp[2 Pi I 3/20] + 429 Exp[2 Pi I 4/20] + 612 Exp[2 Pi I 5/20] + -306 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|"e" -> -540 Exp[2 Pi I 3/5], "m" -> 8|>,
                <|
                  "e" -> (-45 + 27 Exp[2 Pi I/20] + -50 Exp[2 Pi I 2/20] + 51 Exp[2 Pi I 3/20] + -45 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (117 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -44 Exp[2 Pi I 3/20] + 75 Exp[2 Pi I 4/20] + -44 Exp[2 Pi I 5/20] + 10 Exp[2 Pi I 6/20] + 117 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|"e" -> -540 Exp[2 Pi I/5], "m" -> -8|>,
                <|
                  "e" -> (-723 Exp[2 Pi I/20] + 480 Exp[2 Pi I 2/20] + 714 Exp[2 Pi I 3/20] + -165 Exp[2 Pi I 4/20] + 714 Exp[2 Pi I 5/20] + 480 Exp[2 Pi I 6/20] + -723 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (2048 Exp[2 Pi I/20] + -1204 Exp[2 Pi I 2/20] + 248 Exp[2 Pi I 3/20] + 1852 Exp[2 Pi I 4/20] + 248 Exp[2 Pi I 5/20] + -1204 Exp[2 Pi I 6/20] + 2048 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-2568 Exp[2 Pi I/20] + 5820 Exp[2 Pi I 2/20] + -2124 Exp[2 Pi I 3/20] + -9900 Exp[2 Pi I 4/20] + -2124 Exp[2 Pi I 5/20] + 5820 Exp[2 Pi I 6/20] + -2568 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-480 Exp[2 Pi I/20] + -10020 Exp[2 Pi I 2/20] + -240 Exp[2 Pi I 3/20] + 8340 Exp[2 Pi I 4/20] + -240 Exp[2 Pi I 5/20] + -10020 Exp[2 Pi I 6/20] + -480 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (552 Exp[2 Pi I/20] + 10860 Exp[2 Pi I 2/20] + 2540 Exp[2 Pi I 3/20] + -14220 Exp[2 Pi I 4/20] + 2540 Exp[2 Pi I 5/20] + 10860 Exp[2 Pi I 6/20] + 552 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-6144 Exp[2 Pi I/20] + 15996 Exp[2 Pi I 2/20] + 4104 Exp[2 Pi I 3/20] + -1428 Exp[2 Pi I 4/20] + 4104 Exp[2 Pi I 5/20] + 15996 Exp[2 Pi I 6/20] + -6144 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-4422 Exp[2 Pi I/20] + 15312 Exp[2 Pi I 2/20] + -10164 Exp[2 Pi I 3/20] + -23166 Exp[2 Pi I 4/20] + -10164 Exp[2 Pi I 5/20] + 15312 Exp[2 Pi I 6/20] + -4422 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (9152 Exp[2 Pi I/20] + -4180 Exp[2 Pi I 2/20] + 4576 Exp[2 Pi I 3/20] + -4180 Exp[2 Pi I 4/20] + 4576 Exp[2 Pi I 5/20] + -4180 Exp[2 Pi I 6/20] + 9152 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-4422 Exp[2 Pi I/20] + -3300 Exp[2 Pi I 2/20] + -8448 Exp[2 Pi I 3/20] + 4290 Exp[2 Pi I 4/20] + -8448 Exp[2 Pi I 5/20] + -3300 Exp[2 Pi I 6/20] + -4422 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (6144 Exp[2 Pi I/20] + 11940 Exp[2 Pi I 2/20] + 10248 Exp[2 Pi I 3/20] + 10740 Exp[2 Pi I 4/20] + 10248 Exp[2 Pi I 5/20] + 11940 Exp[2 Pi I 6/20] + 6144 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-7664 Exp[2 Pi I/20] + 3076 Exp[2 Pi I 2/20] + 5244 Exp[2 Pi I 3/20] + -13548 Exp[2 Pi I 4/20] + 5244 Exp[2 Pi I 5/20] + 3076 Exp[2 Pi I 6/20] + -7664 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-480 Exp[2 Pi I/20] + 8340 Exp[2 Pi I 2/20] + -240 Exp[2 Pi I 3/20] + -10020 Exp[2 Pi I 4/20] + -240 Exp[2 Pi I 5/20] + 8340 Exp[2 Pi I 6/20] + -480 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (288 Exp[2 Pi I/20] + 900 Exp[2 Pi I 2/20] + -2796 Exp[2 Pi I 3/20] + -2700 Exp[2 Pi I 4/20] + -2796 Exp[2 Pi I 5/20] + 900 Exp[2 Pi I 6/20] + 288 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-2048 Exp[2 Pi I/20] + 148 Exp[2 Pi I 2/20] + -1800 Exp[2 Pi I 3/20] + -2204 Exp[2 Pi I 4/20] + -1800 Exp[2 Pi I 5/20] + 148 Exp[2 Pi I 6/20] + -2048 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (969 Exp[2 Pi I/20] + 102 Exp[2 Pi I 2/20] + -336 Exp[2 Pi I 3/20] + 459 Exp[2 Pi I 4/20] + -336 Exp[2 Pi I 5/20] + 102 Exp[2 Pi I 6/20] + 969 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|"e" -> (-540 + -540 Exp[2 Pi I/5] + -540 Exp[2 Pi I 2/5]), "m" -> 8|>,
                <|
                  "e" -> (-47 Exp[2 Pi I/20] + 20 Exp[2 Pi I 2/20] + 54 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + 54 Exp[2 Pi I 5/20] + 20 Exp[2 Pi I 6/20] + -47 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (20 + -47 Exp[2 Pi I/20] + -20 Exp[2 Pi I 2/20] + 94 Exp[2 Pi I 3/20] + -101 Exp[2 Pi I 5/20] + -15 Exp[2 Pi I 6/20] + -7 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|"e" -> (-540 Exp[2 Pi I/5] + -540 Exp[2 Pi I 2/5]), "m" -> -8|>,
                <|
                  "e" -> (102 + 969 Exp[2 Pi I/20] + -102 Exp[2 Pi I 2/20] + -1938 Exp[2 Pi I 3/20] + 1305 Exp[2 Pi I 5/20] + -561 Exp[2 Pi I 6/20] + -633 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-148 + 2048 Exp[2 Pi I/20] + 148 Exp[2 Pi I 2/20] + -4096 Exp[2 Pi I 3/20] + 248 Exp[2 Pi I 5/20] + -2056 Exp[2 Pi I 6/20] + -3848 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (900 + 288 Exp[2 Pi I/20] + -900 Exp[2 Pi I 2/20] + -576 Exp[2 Pi I 3/20] + 3084 Exp[2 Pi I 5/20] + 1800 Exp[2 Pi I 6/20] + 2508 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-8340 + 480 Exp[2 Pi I/20] + 8340 Exp[2 Pi I 2/20] + -960 Exp[2 Pi I 3/20] + 240 Exp[2 Pi I 5/20] + -1680 Exp[2 Pi I 6/20] + -720 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (3076 + -7664 Exp[2 Pi I/20] + -3076 Exp[2 Pi I 2/20] + 15328 Exp[2 Pi I 3/20] + -12908 Exp[2 Pi I 5/20] + 10472 Exp[2 Pi I 6/20] + 2420 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-11940 + -6144 Exp[2 Pi I/20] + 11940 Exp[2 Pi I 2/20] + 12288 Exp[2 Pi I 3/20] + 4104 Exp[2 Pi I 5/20] + 22680 Exp[2 Pi I 6/20] + 16392 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-3300 + -4422 Exp[2 Pi I/20] + 3300 Exp[2 Pi I 2/20] + 8844 Exp[2 Pi I 3/20] + 4026 Exp[2 Pi I 5/20] + -990 Exp[2 Pi I 6/20] + 12870 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (4180 + -9152 Exp[2 Pi I/20] + -4180 Exp[2 Pi I 2/20] + 18304 Exp[2 Pi I 3/20] + -4576 Exp[2 Pi I 5/20] + -8360 Exp[2 Pi I 6/20] + 13728 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (15312 + -4422 Exp[2 Pi I/20] + -15312 Exp[2 Pi I 2/20] + 8844 Exp[2 Pi I 3/20] + 5742 Exp[2 Pi I 5/20] + 7854 Exp[2 Pi I 6/20] + 14586 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-15996 + 6144 Exp[2 Pi I/20] + 15996 Exp[2 Pi I 2/20] + -12288 Exp[2 Pi I 3/20] + 10248 Exp[2 Pi I 5/20] + 14568 Exp[2 Pi I 6/20] + -2040 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (10860 + 552 Exp[2 Pi I/20] + -10860 Exp[2 Pi I 2/20] + -1104 Exp[2 Pi I 3/20] + -1988 Exp[2 Pi I 5/20] + 3360 Exp[2 Pi I 6/20] + -3092 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (10020 + 480 Exp[2 Pi I/20] + -10020 Exp[2 Pi I 2/20] + -960 Exp[2 Pi I 3/20] + 240 Exp[2 Pi I 5/20] + -1680 Exp[2 Pi I 6/20] + -720 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (5820 + -2568 Exp[2 Pi I/20] + -5820 Exp[2 Pi I 2/20] + 5136 Exp[2 Pi I 3/20] + -444 Exp[2 Pi I 5/20] + 4080 Exp[2 Pi I 6/20] + 4692 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (1204 + -2048 Exp[2 Pi I/20] + -1204 Exp[2 Pi I 2/20] + 4096 Exp[2 Pi I 3/20] + -1800 Exp[2 Pi I 5/20] + 648 Exp[2 Pi I 6/20] + 2296 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (480 + -723 Exp[2 Pi I/20] + -480 Exp[2 Pi I 2/20] + 1446 Exp[2 Pi I 3/20] + -1437 Exp[2 Pi I 5/20] + -315 Exp[2 Pi I 6/20] + 9 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-540 + -540 Exp[2 Pi I/5] + -540 Exp[2 Pi I 2/5] + -540 Exp[2 Pi I 3/5]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (10 + 117 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -234 Exp[2 Pi I 3/20] + 161 Exp[2 Pi I 5/20] + -85 Exp[2 Pi I 6/20] + -73 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-95 + 27 Exp[2 Pi I/20] + 50 Exp[2 Pi I 2/20] + -39 Exp[2 Pi I 3/20] + -50 Exp[2 Pi I 4/20] + 51 Exp[2 Pi I 5/20] + 95 Exp[2 Pi I 6/20] + -78 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|"e" -> 540 Exp[2 Pi I 2/5], "m" -> -8|>,
                <|
                  "e" -> (777 + 531 Exp[2 Pi I/20] + -348 Exp[2 Pi I 2/20] + -225 Exp[2 Pi I 3/20] + 348 Exp[2 Pi I 4/20] + -81 Exp[2 Pi I 5/20] + -777 Exp[2 Pi I 6/20] + -450 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-852 + -4096 Exp[2 Pi I/20] + -852 Exp[2 Pi I 2/20] + 3848 Exp[2 Pi I 3/20] + 852 Exp[2 Pi I 4/20] + -3600 Exp[2 Pi I 5/20] + 852 Exp[2 Pi I 6/20] + 7696 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-1260 + -1608 Exp[2 Pi I/20] + -3180 Exp[2 Pi I 2/20] + 996 Exp[2 Pi I 3/20] + 3180 Exp[2 Pi I 4/20] + -384 Exp[2 Pi I 5/20] + 1260 Exp[2 Pi I 6/20] + 1992 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (8340 + -480 Exp[2 Pi I/20] + -8340 Exp[2 Pi I 2/20] + -240 Exp[2 Pi I 3/20] + 8340 Exp[2 Pi I 4/20] + 960 Exp[2 Pi I 5/20] + -8340 Exp[2 Pi I 6/20] + -480 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-29404 + -5496 Exp[2 Pi I/20] + 4036 Exp[2 Pi I 2/20] + 5228 Exp[2 Pi I 3/20] + -4036 Exp[2 Pi I 4/20] + -4960 Exp[2 Pi I 5/20] + 29404 Exp[2 Pi I 6/20] + 10456 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (6684 + 12288 Exp[2 Pi I/20] + 6684 Exp[2 Pi I 2/20] + -16392 Exp[2 Pi I 3/20] + -6684 Exp[2 Pi I 4/20] + 20496 Exp[2 Pi I 5/20] + -6684 Exp[2 Pi I 6/20] + -32784 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-3234 + -16170 Exp[2 Pi I/20] + -5544 Exp[2 Pi I 2/20] + 9438 Exp[2 Pi I 3/20] + 5544 Exp[2 Pi I 4/20] + -2706 Exp[2 Pi I 5/20] + 3234 Exp[2 Pi I 6/20] + 18876 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-4180 + 9152 Exp[2 Pi I/20] + 4180 Exp[2 Pi I 2/20] + 4576 Exp[2 Pi I 3/20] + -4180 Exp[2 Pi I 4/20] + -18304 Exp[2 Pi I 5/20] + 4180 Exp[2 Pi I 6/20] + 9152 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (8382 + -29898 Exp[2 Pi I/20] + -6468 Exp[2 Pi I 2/20] + 18018 Exp[2 Pi I 3/20] + 6468 Exp[2 Pi I 4/20] + -6138 Exp[2 Pi I 5/20] + -8382 Exp[2 Pi I 6/20] + 36036 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (2628 + -12288 Exp[2 Pi I/20] + 2628 Exp[2 Pi I 2/20] + 2040 Exp[2 Pi I 3/20] + -2628 Exp[2 Pi I 4/20] + 8208 Exp[2 Pi I 5/20] + -2628 Exp[2 Pi I 6/20] + 4080 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (29508 + 13952 Exp[2 Pi I/20] + -17972 Exp[2 Pi I 2/20] + -5900 Exp[2 Pi I 3/20] + 17972 Exp[2 Pi I 4/20] + -2152 Exp[2 Pi I 5/20] + -29508 Exp[2 Pi I 6/20] + -11800 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-10020 + -480 Exp[2 Pi I/20] + 10020 Exp[2 Pi I 2/20] + -240 Exp[2 Pi I 3/20] + -10020 Exp[2 Pi I 4/20] + 960 Exp[2 Pi I 5/20] + 10020 Exp[2 Pi I 6/20] + -480 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (2100 + -10512 Exp[2 Pi I/20] + -3540 Exp[2 Pi I 2/20] + 6204 Exp[2 Pi I 3/20] + 3540 Exp[2 Pi I 4/20] + -1896 Exp[2 Pi I 5/20] + -2100 Exp[2 Pi I 6/20] + 12408 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (500 + 4096 Exp[2 Pi I/20] + 500 Exp[2 Pi I 2/20] + -2296 Exp[2 Pi I 3/20] + -500 Exp[2 Pi I 4/20] + 496 Exp[2 Pi I 5/20] + -500 Exp[2 Pi I 6/20] + -4592 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (681 + 471 Exp[2 Pi I/20] + -234 Exp[2 Pi I 2/20] + -399 Exp[2 Pi I 3/20] + 234 Exp[2 Pi I 4/20] + 327 Exp[2 Pi I 5/20] + -681 Exp[2 Pi I 6/20] + -798 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (225 + 63 Exp[2 Pi I/20] + -80 Exp[2 Pi I 2/20] + -41 Exp[2 Pi I 3/20] + 80 Exp[2 Pi I 4/20] + 19 Exp[2 Pi I 5/20] + -225 Exp[2 Pi I 6/20] + -82 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gu", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (2005492995 + -2438355495 Exp[2 Pi I/20] + 642919005 Exp[2 Pi I 2/20] + 2594333175 Exp[2 Pi I 3/20] + 2005492995 Exp[2 Pi I 4/20] + -5032688670 Exp[2 Pi I 5/20] + 2516344335 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (-36036116480 + -6467697600 Exp[2 Pi I/20] + 18421310630 Exp[2 Pi I 2/20] + -10854072320 Exp[2 Pi I 3/20] + -36036116480 Exp[2 Pi I 4/20] + 4386374720 Exp[2 Pi I 5/20] + -2193187360 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (44986348821 + 5565729297 Exp[2 Pi I/20] + 28050602667 Exp[2 Pi I 2/20] + -2855083649 Exp[2 Pi I 3/20] + 44986348821 Exp[2 Pi I 4/20] + 8420812946 Exp[2 Pi I 5/20] + -4210406473 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-5409521312 + 164024658304 Exp[2 Pi I/20] + 12336258896 Exp[2 Pi I 2/20] + -105080499008 Exp[2 Pi I 3/20] + -5409521312 Exp[2 Pi I 4/20] + 269105157312 Exp[2 Pi I 5/20] + -134552578656 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (30990730380 + -452031559580 Exp[2 Pi I/20] + -222847128540 Exp[2 Pi I 2/20] + 22278928060 Exp[2 Pi I 3/20] + 30990730380 Exp[2 Pi I 4/20] + -474310487640 Exp[2 Pi I 5/20] + 237155243820 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (580677959680 + 121661601600 Exp[2 Pi I/20] + 148464014440 Exp[2 Pi I 2/20] + 204172165120 Exp[2 Pi I 3/20] + 580677959680 Exp[2 Pi I 4/20] + -82510563520 Exp[2 Pi I 5/20] + 41255281760 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-513913331932 + 412362175316 Exp[2 Pi I/20] + -545258485044 Exp[2 Pi I 2/20] + -228628029812 Exp[2 Pi I 3/20] + -513913331932 Exp[2 Pi I 4/20] + 640990205128 Exp[2 Pi I 5/20] + -320495102564 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-233748263008 + -633740957824 Exp[2 Pi I/20] + 533056239664 Exp[2 Pi I 2/20] + 405998810048 Exp[2 Pi I 3/20] + -233748263008 Exp[2 Pi I 4/20] + -1039739767872 Exp[2 Pi I 5/20] + 519869883936 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (489871330234 + -400650615794 Exp[2 Pi I/20] + -325629586282 Exp[2 Pi I 2/20] + 221037600498 Exp[2 Pi I 3/20] + 489871330234 Exp[2 Pi I 4/20] + -621688216292 Exp[2 Pi I 5/20] + 310844108146 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-738837299200 + -465176712000 Exp[2 Pi I/20] + 888127683300 Exp[2 Pi I 2/20] + -780658278400 Exp[2 Pi I 3/20] + -738837299200 Exp[2 Pi I 4/20] + 315481566400 Exp[2 Pi I 5/20] + -157740783200 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (661319190246 + 1563263111982 Exp[2 Pi I/20] + 478542986922 Exp[2 Pi I 2/20] + 580881532946 Exp[2 Pi I 3/20] + 661319190246 Exp[2 Pi I 4/20] + 982381579036 Exp[2 Pi I 5/20] + -491190789518 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-233748263008 + 86217213056 Exp[2 Pi I/20] + 533056239664 Exp[2 Pi I 2/20] + -55234059712 Exp[2 Pi I 3/20] + -233748263008 Exp[2 Pi I 4/20] + 141451272768 Exp[2 Pi I 5/20] + -70725636384 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (68373866652 + -563785517932 Exp[2 Pi I/20] + -15294118476 Exp[2 Pi I 2/20] + -525041447476 Exp[2 Pi I 3/20] + 68373866652 Exp[2 Pi I 4/20] + -38744070456 Exp[2 Pi I 5/20] + 19372035228 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-644550000640 + -98240116800 Exp[2 Pi I/20] + -71685909400 Exp[2 Pi I 2/20] + -164866293760 Exp[2 Pi I 3/20] + -644550000640 Exp[2 Pi I 4/20] + 66626176960 Exp[2 Pi I 5/20] + -33313088480 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (189356333620 + 684837282340 Exp[2 Pi I/20] + 32373634140 Exp[2 Pi I 2/20] + 282107793020 Exp[2 Pi I 3/20] + 189356333620 Exp[2 Pi I 4/20] + 402729489320 Exp[2 Pi I 5/20] + -201364744660 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-5409521312 + -75961398656 Exp[2 Pi I/20] + 12336258896 Exp[2 Pi I 2/20] + 48663790912 Exp[2 Pi I 3/20] + -5409521312 Exp[2 Pi I 4/20] + -124625189568 Exp[2 Pi I 5/20] + 62312594784 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (44215146779 + -2183567839 Exp[2 Pi I/20] + 25504290613 Exp[2 Pi I 2/20] + 5503824783 Exp[2 Pi I 3/20] + 44215146779 Exp[2 Pi I 4/20] + -7687392622 Exp[2 Pi I 5/20] + 3843696311 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|"e" -> -24896308390 Exp[2 Pi I 3/5], "m" -> 8|>,
                <|
                  "e" -> (6874293165 + 1474161225 Exp[2 Pi I/20] + 3781283715 Exp[2 Pi I 2/20] + 2550436455 Exp[2 Pi I 3/20] + 6874293165 Exp[2 Pi I 4/20] + -1076275230 Exp[2 Pi I 5/20] + 538137615 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-13393707645 Exp[2 Pi I/20] + -15435980895 Exp[2 Pi I 2/20] + 16816814430 Exp[2 Pi I 3/20] + 19061622015 Exp[2 Pi I 4/20] + 16816814430 Exp[2 Pi I 5/20] + -15435980895 Exp[2 Pi I 6/20] + -13393707645 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (-93521170960 Exp[2 Pi I/20] + -90186566400 Exp[2 Pi I 2/20] + 112578660880 Exp[2 Pi I 3/20] + 178697674630 Exp[2 Pi I 4/20] + 112578660880 Exp[2 Pi I 5/20] + -90186566400 Exp[2 Pi I 6/20] + -93521170960 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-629428637269 Exp[2 Pi I/20] + -577304557353 Exp[2 Pi I 2/20] + 490511454558 Exp[2 Pi I 3/20] + 882089292089 Exp[2 Pi I 4/20] + 490511454558 Exp[2 Pi I 5/20] + -577304557353 Exp[2 Pi I 6/20] + -629428637269 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-3266906032224 Exp[2 Pi I/20] + -3380789500064 Exp[2 Pi I 2/20] + 2130711356448 Exp[2 Pi I 3/20] + 4691663704912 Exp[2 Pi I 4/20] + 2130711356448 Exp[2 Pi I 5/20] + -3380789500064 Exp[2 Pi I 6/20] + -3266906032224 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-6473706919460 Exp[2 Pi I/20] + -7646560604540 Exp[2 Pi I 2/20] + 4019073298120 Exp[2 Pi I 3/20] + 12391695169420 Exp[2 Pi I 4/20] + 4019073298120 Exp[2 Pi I 5/20] + -7646560604540 Exp[2 Pi I 6/20] + -6473706919460 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (31559694880 Exp[2 Pi I/20] + -2597387143680 Exp[2 Pi I 2/20] + -991515673120 Exp[2 Pi I 3/20] + 4160458650600 Exp[2 Pi I 4/20] + -991515673120 Exp[2 Pi I 5/20] + -2597387143680 Exp[2 Pi I 6/20] + 31559694880 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (12845020456268 Exp[2 Pi I/20] + 9775650280396 Exp[2 Pi I 2/20] + -8761063727416 Exp[2 Pi I 3/20] + -15449224043708 Exp[2 Pi I 4/20] + -8761063727416 Exp[2 Pi I 5/20] + 9775650280396 Exp[2 Pi I 6/20] + 12845020456268 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (5481725562144 Exp[2 Pi I/20] + 5700264081824 Exp[2 Pi I 2/20] + -4697848123488 Exp[2 Pi I 3/20] + -4920751690192 Exp[2 Pi I 4/20] + -4697848123488 Exp[2 Pi I 5/20] + 5700264081824 Exp[2 Pi I 6/20] + 5481725562144 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-21443349966038 Exp[2 Pi I/20] + -32029777175682 Exp[2 Pi I 2/20] + 13950674476596 Exp[2 Pi I 3/20] + 52607228682866 Exp[2 Pi I 4/20] + 13950674476596 Exp[2 Pi I 5/20] + -32029777175682 Exp[2 Pi I 6/20] + -21443349966038 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> 7542731524900 Exp[2 Pi I/5], "m" -> 0|>,
                <|
                  "e" -> (13652672018986 Exp[2 Pi I/20] + 31645154857602 Exp[2 Pi I 2/20] + -7712501265612 Exp[2 Pi I 3/20] + -49110929476466 Exp[2 Pi I 4/20] + -7712501265612 Exp[2 Pi I 5/20] + 31645154857602 Exp[2 Pi I 6/20] + 13652672018986 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-15762144411936 Exp[2 Pi I/20] + -14419428820576 Exp[2 Pi I 2/20] + 8730725938272 Exp[2 Pi I 3/20] + 25783272642608 Exp[2 Pi I 4/20] + 8730725938272 Exp[2 Pi I 5/20] + -14419428820576 Exp[2 Pi I 6/20] + -15762144411936 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (15767936216396 Exp[2 Pi I/20] + 19447198531124 Exp[2 Pi I 2/20] + -10087128563512 Exp[2 Pi I 3/20] + -32056176706372 Exp[2 Pi I 4/20] + -10087128563512 Exp[2 Pi I 5/20] + 19447198531124 Exp[2 Pi I 6/20] + 15767936216396 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-682903167520 Exp[2 Pi I/20] + 1425580853760 Exp[2 Pi I 2/20] + 1578307148320 Exp[2 Pi I 3/20] + -2751976183320 Exp[2 Pi I 4/20] + 1578307148320 Exp[2 Pi I 5/20] + 1425580853760 Exp[2 Pi I 6/20] + -682903167520 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (3555097325020 Exp[2 Pi I/20] + 8842146178940 Exp[2 Pi I 2/20] + -2192633482040 Exp[2 Pi I 3/20] + -13504164289420 Exp[2 Pi I 4/20] + -2192633482040 Exp[2 Pi I 5/20] + 8842146178940 Exp[2 Pi I 6/20] + 3555097325020 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (3814383959136 Exp[2 Pi I/20] + 3325774800736 Exp[2 Pi I 2/20] + -2345479997472 Exp[2 Pi I 3/20] + -5543011072688 Exp[2 Pi I 4/20] + -2345479997472 Exp[2 Pi I 5/20] + 3325774800736 Exp[2 Pi I 6/20] + 3814383959136 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (684037126187 Exp[2 Pi I/20] + 513369455913 Exp[2 Pi I 2/20] + -321514096674 Exp[2 Pi I 3/20] + -886245114809 Exp[2 Pi I 4/20] + -321514096674 Exp[2 Pi I 5/20] + 513369455913 Exp[2 Pi I 6/20] + 684037126187 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-72507557360 Exp[2 Pi I/20] + -208509154560 Exp[2 Pi I 2/20] + 36995636720 Exp[2 Pi I 3/20] + 382004581510 Exp[2 Pi I 4/20] + 36995636720 Exp[2 Pi I 5/20] + -208509154560 Exp[2 Pi I 6/20] + -72507557360 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-141949148925 Exp[2 Pi I/20] + -125991418785 Exp[2 Pi I 2/20] + 98507755230 Exp[2 Pi I 3/20] + 199159773825 Exp[2 Pi I 4/20] + 98507755230 Exp[2 Pi I 5/20] + -125991418785 Exp[2 Pi I 6/20] + -141949148925 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-125991418785 + -141949148925 Exp[2 Pi I/20] + 125991418785 Exp[2 Pi I 2/20] + 283898297850 Exp[2 Pi I 3/20] + -240456904155 Exp[2 Pi I 5/20] + -73168355040 Exp[2 Pi I 6/20] + 43441393695 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (208509154560 + 72507557360 Exp[2 Pi I/20] + -208509154560 Exp[2 Pi I 2/20] + -145015114720 Exp[2 Pi I 3/20] + 109503194080 Exp[2 Pi I 5/20] + 173495426950 Exp[2 Pi I 6/20] + -35511920640 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (513369455913 + 684037126187 Exp[2 Pi I/20] + -513369455913 Exp[2 Pi I 2/20] + -1368074252374 Exp[2 Pi I 3/20] + 1005551222861 Exp[2 Pi I 5/20] + 372875658896 Exp[2 Pi I 6/20] + -362523029513 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-3325774800736 + -3814383959136 Exp[2 Pi I/20] + 3325774800736 Exp[2 Pi I 2/20] + 7628767918272 Exp[2 Pi I 3/20] + -6159863956608 Exp[2 Pi I 5/20] + -2217236271952 Exp[2 Pi I 6/20] + 1468903961664 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (8842146178940 + 3555097325020 Exp[2 Pi I/20] + -8842146178940 Exp[2 Pi I 2/20] + -7110194650040 Exp[2 Pi I 3/20] + 5747730807060 Exp[2 Pi I 5/20] + 4662018110480 Exp[2 Pi I 6/20] + -1362463842980 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-1425580853760 + 682903167520 Exp[2 Pi I/20] + 1425580853760 Exp[2 Pi I 2/20] + -1365806335040 Exp[2 Pi I 3/20] + 2261210315840 Exp[2 Pi I 5/20] + -1326395329560 Exp[2 Pi I 6/20] + 895403980800 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (19447198531124 + 15767936216396 Exp[2 Pi I/20] + -19447198531124 Exp[2 Pi I 2/20] + -31535872432792 Exp[2 Pi I 3/20] + 25855064779908 Exp[2 Pi I 5/20] + 12608978175248 Exp[2 Pi I 6/20] + -5680807652884 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (14419428820576 + 15762144411936 Exp[2 Pi I/20] + -14419428820576 Exp[2 Pi I 2/20] + -31524288823872 Exp[2 Pi I 3/20] + 24492870350208 Exp[2 Pi I 5/20] + 11363843822032 Exp[2 Pi I 6/20] + -7031418473664 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (31645154857602 + 13652672018986 Exp[2 Pi I/20] + -31645154857602 Exp[2 Pi I 2/20] + -27305344037972 Exp[2 Pi I 3/20] + 21365173284598 Exp[2 Pi I 5/20] + 17465774618864 Exp[2 Pi I 6/20] + -5940170753374 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (7542731524900 + 7542731524900 Exp[2 Pi I/5] + 7542731524900 Exp[2 Pi I 2/5] + 7542731524900 Exp[2 Pi I 3/5]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-32029777175682 + -21443349966038 Exp[2 Pi I/20] + 32029777175682 Exp[2 Pi I 2/20] + 42886699932076 Exp[2 Pi I 3/20] + -35394024442634 Exp[2 Pi I 5/20] + -20577451507184 Exp[2 Pi I 6/20] + 7492675489442 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-5700264081824 + -5481725562144 Exp[2 Pi I/20] + 5700264081824 Exp[2 Pi I 2/20] + 10963451124288 Exp[2 Pi I 3/20] + -10179573685632 Exp[2 Pi I 5/20] + 779512391632 Exp[2 Pi I 6/20] + 783877438656 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (9775650280396 + 12845020456268 Exp[2 Pi I/20] + -9775650280396 Exp[2 Pi I 2/20] + -25690040912536 Exp[2 Pi I 3/20] + 21606084183684 Exp[2 Pi I 5/20] + 5673573763312 Exp[2 Pi I 6/20] + -4083956728852 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (2597387143680 + -31559694880 Exp[2 Pi I/20] + -2597387143680 Exp[2 Pi I 2/20] + 63119389760 Exp[2 Pi I 3/20] + -1023075368000 Exp[2 Pi I 5/20] + 1563071506920 Exp[2 Pi I 6/20] + -959955978240 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-7646560604540 + -6473706919460 Exp[2 Pi I/20] + 7646560604540 Exp[2 Pi I 2/20] + 12947413838920 Exp[2 Pi I 3/20] + -10492780217580 Exp[2 Pi I 5/20] + -4745134564880 Exp[2 Pi I 6/20] + 2454633621340 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (3380789500064 + 3266906032224 Exp[2 Pi I/20] + -3380789500064 Exp[2 Pi I 2/20] + -6533812064448 Exp[2 Pi I 3/20] + 5397617388672 Exp[2 Pi I 5/20] + 1310874204848 Exp[2 Pi I 6/20] + -1136194675776 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-577304557353 + -629428637269 Exp[2 Pi I/20] + 577304557353 Exp[2 Pi I 2/20] + 1258857274538 Exp[2 Pi I 3/20] + -1119940091827 Exp[2 Pi I 5/20] + -304784734736 Exp[2 Pi I 6/20] + 138917182711 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (90186566400 + 93521170960 Exp[2 Pi I/20] + -90186566400 Exp[2 Pi I 2/20] + -187042341920 Exp[2 Pi I 3/20] + 206099831840 Exp[2 Pi I 5/20] + 88511108230 Exp[2 Pi I 6/20] + 19057489920 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-15435980895 + -13393707645 Exp[2 Pi I/20] + 15435980895 Exp[2 Pi I 2/20] + 26787415290 Exp[2 Pi I 3/20] + -30210522075 Exp[2 Pi I 5/20] + -3625641120 Exp[2 Pi I 6/20] + -3423106785 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (10655576880 + 1474161225 Exp[2 Pi I/20] + -3781283715 Exp[2 Pi I 2/20] + -2012298840 Exp[2 Pi I 3/20] + 3781283715 Exp[2 Pi I 4/20] + 2550436455 Exp[2 Pi I 5/20] + -10655576880 Exp[2 Pi I 6/20] + -4024597680 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|"e" -> 24896308390 Exp[2 Pi I 2/5], "m" -> -8|>,
                <|
                  "e" -> (69719437392 + -2183567839 Exp[2 Pi I/20] + -25504290613 Exp[2 Pi I 2/20] + -1660128472 Exp[2 Pi I 3/20] + 25504290613 Exp[2 Pi I 4/20] + 5503824783 Exp[2 Pi I 5/20] + -69719437392 Exp[2 Pi I 6/20] + -3320256944 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-6926737584 + 75961398656 Exp[2 Pi I/20] + 12336258896 Exp[2 Pi I 2/20] + -13648803872 Exp[2 Pi I 3/20] + -12336258896 Exp[2 Pi I 4/20] + -48663790912 Exp[2 Pi I 5/20] + 6926737584 Exp[2 Pi I 6/20] + -27297607744 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (221729967760 + 684837282340 Exp[2 Pi I/20] + -32373634140 Exp[2 Pi I 2/20] + -483472537680 Exp[2 Pi I 3/20] + 32373634140 Exp[2 Pi I 4/20] + 282107793020 Exp[2 Pi I 5/20] + -221729967760 Exp[2 Pi I 6/20] + -966945075360 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (716235910040 + 98240116800 Exp[2 Pi I/20] + -71685909400 Exp[2 Pi I 2/20] + -131553205280 Exp[2 Pi I 3/20] + 71685909400 Exp[2 Pi I 4/20] + 164866293760 Exp[2 Pi I 5/20] + -716235910040 Exp[2 Pi I 6/20] + -263106410560 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (53079748176 + -563785517932 Exp[2 Pi I/20] + 15294118476 Exp[2 Pi I 2/20] + 544413482704 Exp[2 Pi I 3/20] + -15294118476 Exp[2 Pi I 4/20] + -525041447476 Exp[2 Pi I 5/20] + -53079748176 Exp[2 Pi I 6/20] + 1088826965408 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-299307976656 + -86217213056 Exp[2 Pi I/20] + 533056239664 Exp[2 Pi I 2/20] + 15491576672 Exp[2 Pi I 3/20] + -533056239664 Exp[2 Pi I 4/20] + 55234059712 Exp[2 Pi I 5/20] + 299307976656 Exp[2 Pi I 6/20] + 30983153344 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1139862177168 + 1563263111982 Exp[2 Pi I/20] + -478542986922 Exp[2 Pi I 2/20] + -1072072322464 Exp[2 Pi I 3/20] + 478542986922 Exp[2 Pi I 4/20] + 580881532946 Exp[2 Pi I 5/20] + -1139862177168 Exp[2 Pi I 6/20] + -2144144644928 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-149290384100 + 465176712000 Exp[2 Pi I/20] + 888127683300 Exp[2 Pi I 2/20] + -622917495200 Exp[2 Pi I 3/20] + -888127683300 Exp[2 Pi I 4/20] + 780658278400 Exp[2 Pi I 5/20] + 149290384100 Exp[2 Pi I 6/20] + -1245834990400 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (164241743952 + -400650615794 Exp[2 Pi I/20] + 325629586282 Exp[2 Pi I 2/20] + 89806507648 Exp[2 Pi I 3/20] + -325629586282 Exp[2 Pi I 4/20] + 221037600498 Exp[2 Pi I 5/20] + -164241743952 Exp[2 Pi I 6/20] + 179613015296 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-299307976656 + 633740957824 Exp[2 Pi I/20] + 533056239664 Exp[2 Pi I 2/20] + -113871073888 Exp[2 Pi I 3/20] + -533056239664 Exp[2 Pi I 4/20] + -405998810048 Exp[2 Pi I 5/20] + 299307976656 Exp[2 Pi I 6/20] + -227742147776 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-1059171816976 + 412362175316 Exp[2 Pi I/20] + 545258485044 Exp[2 Pi I 2/20] + -91867072752 Exp[2 Pi I 3/20] + -545258485044 Exp[2 Pi I 4/20] + -228628029812 Exp[2 Pi I 5/20] + 1059171816976 Exp[2 Pi I 6/20] + -183734145504 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-729141974120 + -121661601600 Exp[2 Pi I/20] + 148464014440 Exp[2 Pi I 2/20] + 162916883360 Exp[2 Pi I 3/20] + -148464014440 Exp[2 Pi I 4/20] + -204172165120 Exp[2 Pi I 5/20] + 729141974120 Exp[2 Pi I 6/20] + 325833766720 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-191856398160 + -452031559580 Exp[2 Pi I/20] + 222847128540 Exp[2 Pi I 2/20] + 214876315760 Exp[2 Pi I 3/20] + -222847128540 Exp[2 Pi I 4/20] + 22278928060 Exp[2 Pi I 5/20] + 191856398160 Exp[2 Pi I 6/20] + 429752631520 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-6926737584 + -164024658304 Exp[2 Pi I/20] + 12336258896 Exp[2 Pi I 2/20] + 29472079648 Exp[2 Pi I 3/20] + -12336258896 Exp[2 Pi I 4/20] + 105080499008 Exp[2 Pi I 5/20] + 6926737584 Exp[2 Pi I 6/20] + 58944159296 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (73036951488 + 5565729297 Exp[2 Pi I/20] + -28050602667 Exp[2 Pi I 2/20] + -1355322824 Exp[2 Pi I 3/20] + 28050602667 Exp[2 Pi I 4/20] + -2855083649 Exp[2 Pi I 5/20] + -73036951488 Exp[2 Pi I 6/20] + -2710645648 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (17614805850 + 6467697600 Exp[2 Pi I/20] + 18421310630 Exp[2 Pi I 2/20] + -8660884960 Exp[2 Pi I 3/20] + -18421310630 Exp[2 Pi I 4/20] + 10854072320 Exp[2 Pi I 5/20] + -17614805850 Exp[2 Pi I 6/20] + -17321769920 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (2648412000 + -2438355495 Exp[2 Pi I/20] + -642919005 Exp[2 Pi I 2/20] + -77988840 Exp[2 Pi I 3/20] + 642919005 Exp[2 Pi I 4/20] + 2594333175 Exp[2 Pi I 5/20] + -2648412000 Exp[2 Pi I 6/20] + -155977680 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-9 + 6 Exp[2 Pi I/60] + -3 Exp[2 Pi I 2/60] + 12 Exp[2 Pi I 5/60] + -6 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 8/60] + -6 Exp[2 Pi I 9/60] + 9 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 11/60] + 6 Exp[2 Pi I 13/60] + 6 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (96 + 16 Exp[2 Pi I 2/60] + -32 Exp[2 Pi I 4/60] + 14 Exp[2 Pi I 5/60] + -32 Exp[2 Pi I 6/60] + -16 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 14/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (31 + 170 Exp[2 Pi I/60] + 85 Exp[2 Pi I 2/60] + -108 Exp[2 Pi I 5/60] + -170 Exp[2 Pi I 7/60] + -85 Exp[2 Pi I 8/60] + -170 Exp[2 Pi I 9/60] + -31 Exp[2 Pi I 10/60] + -170 Exp[2 Pi I 11/60] + 170 Exp[2 Pi I 13/60] + 170 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (352 Exp[2 Pi I/60] + 96 Exp[2 Pi I 2/60] + -192 Exp[2 Pi I 4/60] + -176 Exp[2 Pi I 5/60] + -192 Exp[2 Pi I 6/60] + -352 Exp[2 Pi I 7/60] + -96 Exp[2 Pi I 8/60] + -352 Exp[2 Pi I 9/60] + -192 Exp[2 Pi I 10/60] + -352 Exp[2 Pi I 11/60] + 352 Exp[2 Pi I 13/60] + 192 Exp[2 Pi I 14/60] + 352 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-180 + 760 Exp[2 Pi I/60] + -380 Exp[2 Pi I 2/60] + -400 Exp[2 Pi I 5/60] + -760 Exp[2 Pi I 7/60] + 380 Exp[2 Pi I 8/60] + -760 Exp[2 Pi I 9/60] + 180 Exp[2 Pi I 10/60] + -760 Exp[2 Pi I 11/60] + 760 Exp[2 Pi I 13/60] + 760 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (1344 + 224 Exp[2 Pi I 2/60] + -448 Exp[2 Pi I 4/60] + -504 Exp[2 Pi I 5/60] + -448 Exp[2 Pi I 6/60] + -224 Exp[2 Pi I 8/60] + 896 Exp[2 Pi I 10/60] + 448 Exp[2 Pi I 14/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-1092 + -728 Exp[2 Pi I/60] + -364 Exp[2 Pi I 2/60] + -1456 Exp[2 Pi I 5/60] + 728 Exp[2 Pi I 7/60] + 364 Exp[2 Pi I 8/60] + 728 Exp[2 Pi I 9/60] + 1092 Exp[2 Pi I 10/60] + 728 Exp[2 Pi I 11/60] + -728 Exp[2 Pi I 13/60] + -728 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (416 Exp[2 Pi I/60] + 1248 Exp[2 Pi I 2/60] + -2496 Exp[2 Pi I 4/60] + -208 Exp[2 Pi I 5/60] + -2496 Exp[2 Pi I 6/60] + -416 Exp[2 Pi I 7/60] + -1248 Exp[2 Pi I 8/60] + -416 Exp[2 Pi I 9/60] + -2496 Exp[2 Pi I 10/60] + -416 Exp[2 Pi I 11/60] + 416 Exp[2 Pi I 13/60] + 2496 Exp[2 Pi I 14/60] + 416 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-286 + -2860 Exp[2 Pi I/60] + 1430 Exp[2 Pi I 2/60] + 3432 Exp[2 Pi I 5/60] + 2860 Exp[2 Pi I 7/60] + -1430 Exp[2 Pi I 8/60] + 2860 Exp[2 Pi I 9/60] + 286 Exp[2 Pi I 10/60] + 2860 Exp[2 Pi I 11/60] + -2860 Exp[2 Pi I 13/60] + -2860 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> -2860 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (-286 + 2860 Exp[2 Pi I/60] + 1430 Exp[2 Pi I 2/60] + -3432 Exp[2 Pi I 5/60] + -2860 Exp[2 Pi I 7/60] + -1430 Exp[2 Pi I 8/60] + -2860 Exp[2 Pi I 9/60] + 286 Exp[2 Pi I 10/60] + -2860 Exp[2 Pi I 11/60] + 2860 Exp[2 Pi I 13/60] + 2860 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (416 Exp[2 Pi I/60] + -1248 Exp[2 Pi I 2/60] + 2496 Exp[2 Pi I 4/60] + -208 Exp[2 Pi I 5/60] + 2496 Exp[2 Pi I 6/60] + -416 Exp[2 Pi I 7/60] + 1248 Exp[2 Pi I 8/60] + -416 Exp[2 Pi I 9/60] + 2496 Exp[2 Pi I 10/60] + -416 Exp[2 Pi I 11/60] + 416 Exp[2 Pi I 13/60] + -2496 Exp[2 Pi I 14/60] + 416 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-1092 + 728 Exp[2 Pi I/60] + -364 Exp[2 Pi I 2/60] + 1456 Exp[2 Pi I 5/60] + -728 Exp[2 Pi I 7/60] + 364 Exp[2 Pi I 8/60] + -728 Exp[2 Pi I 9/60] + 1092 Exp[2 Pi I 10/60] + -728 Exp[2 Pi I 11/60] + 728 Exp[2 Pi I 13/60] + 728 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-1344 + -224 Exp[2 Pi I 2/60] + 448 Exp[2 Pi I 4/60] + -504 Exp[2 Pi I 5/60] + 448 Exp[2 Pi I 6/60] + 224 Exp[2 Pi I 8/60] + -896 Exp[2 Pi I 10/60] + -448 Exp[2 Pi I 14/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-180 + -760 Exp[2 Pi I/60] + -380 Exp[2 Pi I 2/60] + 400 Exp[2 Pi I 5/60] + 760 Exp[2 Pi I 7/60] + 380 Exp[2 Pi I 8/60] + 760 Exp[2 Pi I 9/60] + 180 Exp[2 Pi I 10/60] + 760 Exp[2 Pi I 11/60] + -760 Exp[2 Pi I 13/60] + -760 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (352 Exp[2 Pi I/60] + -96 Exp[2 Pi I 2/60] + 192 Exp[2 Pi I 4/60] + -176 Exp[2 Pi I 5/60] + 192 Exp[2 Pi I 6/60] + -352 Exp[2 Pi I 7/60] + 96 Exp[2 Pi I 8/60] + -352 Exp[2 Pi I 9/60] + 192 Exp[2 Pi I 10/60] + -352 Exp[2 Pi I 11/60] + 352 Exp[2 Pi I 13/60] + -192 Exp[2 Pi I 14/60] + 352 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (31 + -170 Exp[2 Pi I/60] + 85 Exp[2 Pi I 2/60] + 108 Exp[2 Pi I 5/60] + 170 Exp[2 Pi I 7/60] + -85 Exp[2 Pi I 8/60] + 170 Exp[2 Pi I 9/60] + -31 Exp[2 Pi I 10/60] + 170 Exp[2 Pi I 11/60] + -170 Exp[2 Pi I 13/60] + -170 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-96 + -16 Exp[2 Pi I 2/60] + 32 Exp[2 Pi I 4/60] + 14 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 10/60] + -32 Exp[2 Pi I 14/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-9 + -6 Exp[2 Pi I/60] + -3 Exp[2 Pi I 2/60] + -12 Exp[2 Pi I 5/60] + 6 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 8/60] + 6 Exp[2 Pi I 9/60] + 9 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 11/60] + -6 Exp[2 Pi I 13/60] + -6 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-9 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 13/60] + 9 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (32 Exp[2 Pi I/60] + -32 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 7/60] + -32 Exp[2 Pi I 9/60] + -14 Exp[2 Pi I 10/60] + -32 Exp[2 Pi I 11/60] + 16 Exp[2 Pi I 13/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (31 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 7/60] + -85 Exp[2 Pi I 13/60] + -31 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-352 + -64 Exp[2 Pi I/60] + -352 Exp[2 Pi I 2/60] + 352 Exp[2 Pi I 4/60] + -128 Exp[2 Pi I 5/60] + 352 Exp[2 Pi I 6/60] + 32 Exp[2 Pi I 7/60] + 352 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 9/60] + 176 Exp[2 Pi I 10/60] + 64 Exp[2 Pi I 11/60] + -32 Exp[2 Pi I 13/60] + -352 Exp[2 Pi I 14/60] + -192 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-180 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 7/60] + 380 Exp[2 Pi I 13/60] + 180 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (448 Exp[2 Pi I/60] + -448 Exp[2 Pi I 5/60] + -224 Exp[2 Pi I 7/60] + -448 Exp[2 Pi I 9/60] + 504 Exp[2 Pi I 10/60] + -448 Exp[2 Pi I 11/60] + 224 Exp[2 Pi I 13/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-1092 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 7/60] + 364 Exp[2 Pi I 13/60] + 1092 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-416 + -832 Exp[2 Pi I/60] + -416 Exp[2 Pi I 2/60] + 416 Exp[2 Pi I 4/60] + -1664 Exp[2 Pi I 5/60] + 416 Exp[2 Pi I 6/60] + 416 Exp[2 Pi I 7/60] + 416 Exp[2 Pi I 8/60] + 832 Exp[2 Pi I 9/60] + 208 Exp[2 Pi I 10/60] + 832 Exp[2 Pi I 11/60] + -416 Exp[2 Pi I 13/60] + -416 Exp[2 Pi I 14/60] + -2496 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-286 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 7/60] + -1430 Exp[2 Pi I 13/60] + 286 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (2860 + 2860 Exp[2 Pi I/3]), "m" -> 0|>,
                <|
                  "e" -> (-286 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 7/60] + -1430 Exp[2 Pi I 13/60] + 286 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-416 + 832 Exp[2 Pi I/60] + -416 Exp[2 Pi I 2/60] + 416 Exp[2 Pi I 4/60] + 1664 Exp[2 Pi I 5/60] + 416 Exp[2 Pi I 6/60] + -416 Exp[2 Pi I 7/60] + 416 Exp[2 Pi I 8/60] + -832 Exp[2 Pi I 9/60] + 208 Exp[2 Pi I 10/60] + -832 Exp[2 Pi I 11/60] + 416 Exp[2 Pi I 13/60] + -416 Exp[2 Pi I 14/60] + 2496 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-1092 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 7/60] + 364 Exp[2 Pi I 13/60] + 1092 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-448 Exp[2 Pi I/60] + 448 Exp[2 Pi I 5/60] + 224 Exp[2 Pi I 7/60] + 448 Exp[2 Pi I 9/60] + 504 Exp[2 Pi I 10/60] + 448 Exp[2 Pi I 11/60] + -224 Exp[2 Pi I 13/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-180 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 7/60] + 380 Exp[2 Pi I 13/60] + 180 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-352 + 64 Exp[2 Pi I/60] + -352 Exp[2 Pi I 2/60] + 352 Exp[2 Pi I 4/60] + 128 Exp[2 Pi I 5/60] + 352 Exp[2 Pi I 6/60] + -32 Exp[2 Pi I 7/60] + 352 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 9/60] + 176 Exp[2 Pi I 10/60] + -64 Exp[2 Pi I 11/60] + 32 Exp[2 Pi I 13/60] + -352 Exp[2 Pi I 14/60] + 192 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (31 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 7/60] + -85 Exp[2 Pi I 13/60] + -31 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-32 Exp[2 Pi I/60] + 32 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 7/60] + 32 Exp[2 Pi I 9/60] + -14 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-9 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 7/60] + 3 Exp[2 Pi I 13/60] + 9 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-15 + -15 Exp[2 Pi I 3/20] + -15 Exp[2 Pi I 4/20] + 15 Exp[2 Pi I 5/20] + 15 Exp[2 Pi I 6/20] + -15 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (28 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 5/20] + 28 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (201 + 23 Exp[2 Pi I 3/20] + -23 Exp[2 Pi I 4/20] + 201 Exp[2 Pi I 5/20] + 23 Exp[2 Pi I 6/20] + 23 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> -880 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-940 + 20 Exp[2 Pi I 3/20] + 20 Exp[2 Pi I 4/20] + 940 Exp[2 Pi I 5/20] + -20 Exp[2 Pi I 6/20] + 20 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-1008 Exp[2 Pi I 3/20] + 504 Exp[2 Pi I 5/20] + -1008 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-1820 + 1820 Exp[2 Pi I 3/20] + -1820 Exp[2 Pi I 4/20] + -1820 Exp[2 Pi I 5/20] + 1820 Exp[2 Pi I 6/20] + 1820 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|"e" -> -1040 Exp[2 Pi I/4], "m" -> -2|>,
                <|
                  "e" -> (2574 + -2002 Exp[2 Pi I 3/20] + -2002 Exp[2 Pi I 4/20] + -2574 Exp[2 Pi I 5/20] + 2002 Exp[2 Pi I 6/20] + -2002 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-5720 Exp[2 Pi I 3/20] + 2860 Exp[2 Pi I 5/20] + -5720 Exp[2 Pi I 7/20]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (2574 + 2002 Exp[2 Pi I 3/20] + -2002 Exp[2 Pi I 4/20] + 2574 Exp[2 Pi I 5/20] + 2002 Exp[2 Pi I 6/20] + 2002 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|"e" -> -1040 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (-1820 + -1820 Exp[2 Pi I 3/20] + -1820 Exp[2 Pi I 4/20] + 1820 Exp[2 Pi I 5/20] + 1820 Exp[2 Pi I 6/20] + -1820 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-1008 Exp[2 Pi I 3/20] + 504 Exp[2 Pi I 5/20] + -1008 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-940 + -20 Exp[2 Pi I 3/20] + 20 Exp[2 Pi I 4/20] + -940 Exp[2 Pi I 5/20] + -20 Exp[2 Pi I 6/20] + -20 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|"e" -> -880 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (201 + -23 Exp[2 Pi I 3/20] + -23 Exp[2 Pi I 4/20] + -201 Exp[2 Pi I 5/20] + 23 Exp[2 Pi I 6/20] + -23 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (28 Exp[2 Pi I 3/20] + -14 Exp[2 Pi I 5/20] + 28 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-15 + 15 Exp[2 Pi I 3/20] + -15 Exp[2 Pi I 4/20] + -15 Exp[2 Pi I 5/20] + 15 Exp[2 Pi I 6/20] + 15 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (3 Exp[2 Pi I/60] + -9 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 9/60] + -3 Exp[2 Pi I 11/60] + 3 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (14 + -16 Exp[2 Pi I/60] + -32 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 7/60] + 16 Exp[2 Pi I 9/60] + -14 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 11/60] + 16 Exp[2 Pi I 13/60] + 48 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-85 Exp[2 Pi I/60] + 31 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 7/60] + 85 Exp[2 Pi I 9/60] + 85 Exp[2 Pi I 11/60] + -85 Exp[2 Pi I 13/60] + -85 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-176 + 32 Exp[2 Pi I/60] + -352 Exp[2 Pi I 2/60] + -128 Exp[2 Pi I 5/60] + 32 Exp[2 Pi I 7/60] + 352 Exp[2 Pi I 8/60] + -32 Exp[2 Pi I 9/60] + 176 Exp[2 Pi I 10/60] + -32 Exp[2 Pi I 11/60] + -32 Exp[2 Pi I 13/60] + 288 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (380 Exp[2 Pi I/60] + -180 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 7/60] + -380 Exp[2 Pi I 9/60] + -380 Exp[2 Pi I 11/60] + 380 Exp[2 Pi I 13/60] + 380 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-504 + -224 Exp[2 Pi I/60] + -448 Exp[2 Pi I 5/60] + -224 Exp[2 Pi I 7/60] + 224 Exp[2 Pi I 9/60] + 504 Exp[2 Pi I 10/60] + 224 Exp[2 Pi I 11/60] + 224 Exp[2 Pi I 13/60] + 672 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (364 Exp[2 Pi I/60] + -1092 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 7/60] + -364 Exp[2 Pi I 9/60] + -364 Exp[2 Pi I 11/60] + 364 Exp[2 Pi I 13/60] + 364 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-208 + 416 Exp[2 Pi I/60] + -416 Exp[2 Pi I 2/60] + -1664 Exp[2 Pi I 5/60] + 416 Exp[2 Pi I 7/60] + 416 Exp[2 Pi I 8/60] + -416 Exp[2 Pi I 9/60] + 208 Exp[2 Pi I 10/60] + -416 Exp[2 Pi I 11/60] + -416 Exp[2 Pi I 13/60] + 3744 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-1430 Exp[2 Pi I/60] + -286 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 7/60] + 1430 Exp[2 Pi I 9/60] + 1430 Exp[2 Pi I 11/60] + -1430 Exp[2 Pi I 13/60] + -1430 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> 2860 Exp[2 Pi I/3], "m" -> 0|>,
                <|
                  "e" -> (-1430 Exp[2 Pi I/60] + -286 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 7/60] + 1430 Exp[2 Pi I 9/60] + 1430 Exp[2 Pi I 11/60] + -1430 Exp[2 Pi I 13/60] + -1430 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-208 + -416 Exp[2 Pi I/60] + -416 Exp[2 Pi I 2/60] + 1664 Exp[2 Pi I 5/60] + -416 Exp[2 Pi I 7/60] + 416 Exp[2 Pi I 8/60] + 416 Exp[2 Pi I 9/60] + 208 Exp[2 Pi I 10/60] + 416 Exp[2 Pi I 11/60] + 416 Exp[2 Pi I 13/60] + -3744 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (364 Exp[2 Pi I/60] + -1092 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 7/60] + -364 Exp[2 Pi I 9/60] + -364 Exp[2 Pi I 11/60] + 364 Exp[2 Pi I 13/60] + 364 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-504 + 224 Exp[2 Pi I/60] + 448 Exp[2 Pi I 5/60] + 224 Exp[2 Pi I 7/60] + -224 Exp[2 Pi I 9/60] + 504 Exp[2 Pi I 10/60] + -224 Exp[2 Pi I 11/60] + -224 Exp[2 Pi I 13/60] + -672 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (380 Exp[2 Pi I/60] + -180 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 7/60] + -380 Exp[2 Pi I 9/60] + -380 Exp[2 Pi I 11/60] + 380 Exp[2 Pi I 13/60] + 380 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-176 + -32 Exp[2 Pi I/60] + -352 Exp[2 Pi I 2/60] + 128 Exp[2 Pi I 5/60] + -32 Exp[2 Pi I 7/60] + 352 Exp[2 Pi I 8/60] + 32 Exp[2 Pi I 9/60] + 176 Exp[2 Pi I 10/60] + 32 Exp[2 Pi I 11/60] + 32 Exp[2 Pi I 13/60] + -288 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-85 Exp[2 Pi I/60] + 31 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 7/60] + 85 Exp[2 Pi I 9/60] + 85 Exp[2 Pi I 11/60] + -85 Exp[2 Pi I 13/60] + -85 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (14 + 16 Exp[2 Pi I/60] + 32 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 7/60] + -16 Exp[2 Pi I 9/60] + -14 Exp[2 Pi I 10/60] + -16 Exp[2 Pi I 11/60] + -16 Exp[2 Pi I 13/60] + -48 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (3 Exp[2 Pi I/60] + -9 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 9/60] + -3 Exp[2 Pi I 11/60] + 3 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (3 + 3 Exp[2 Pi I 2/60] + -3 Exp[2 Pi I 4/60] + -12 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 6/60] + 6 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 8/60] + -9 Exp[2 Pi I 10/60] + -6 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 14/60] + 12 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (144 + -16 Exp[2 Pi I 2/60] + -16 Exp[2 Pi I 4/60] + -14 Exp[2 Pi I 5/60] + -16 Exp[2 Pi I 6/60] + 16 Exp[2 Pi I 8/60] + -64 Exp[2 Pi I 10/60] + 16 Exp[2 Pi I 14/60] + 14 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-85 + -85 Exp[2 Pi I 2/60] + 85 Exp[2 Pi I 4/60] + 108 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 6/60] + 170 Exp[2 Pi I 7/60] + 85 Exp[2 Pi I 8/60] + 31 Exp[2 Pi I 10/60] + -170 Exp[2 Pi I 13/60] + -85 Exp[2 Pi I 14/60] + -108 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-288 + -96 Exp[2 Pi I 2/60] + -96 Exp[2 Pi I 4/60] + 176 Exp[2 Pi I 5/60] + -96 Exp[2 Pi I 6/60] + 352 Exp[2 Pi I 7/60] + 96 Exp[2 Pi I 8/60] + 192 Exp[2 Pi I 10/60] + -352 Exp[2 Pi I 13/60] + 96 Exp[2 Pi I 14/60] + -176 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (380 + 380 Exp[2 Pi I 2/60] + -380 Exp[2 Pi I 4/60] + 400 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 6/60] + 760 Exp[2 Pi I 7/60] + -380 Exp[2 Pi I 8/60] + -180 Exp[2 Pi I 10/60] + -760 Exp[2 Pi I 13/60] + 380 Exp[2 Pi I 14/60] + -400 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (2016 + -224 Exp[2 Pi I 2/60] + -224 Exp[2 Pi I 4/60] + 504 Exp[2 Pi I 5/60] + -224 Exp[2 Pi I 6/60] + 224 Exp[2 Pi I 8/60] + -896 Exp[2 Pi I 10/60] + 224 Exp[2 Pi I 14/60] + -504 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (364 + 364 Exp[2 Pi I 2/60] + -364 Exp[2 Pi I 4/60] + 1456 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 6/60] + -728 Exp[2 Pi I 7/60] + -364 Exp[2 Pi I 8/60] + -1092 Exp[2 Pi I 10/60] + 728 Exp[2 Pi I 13/60] + 364 Exp[2 Pi I 14/60] + -1456 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-3744 + -1248 Exp[2 Pi I 2/60] + -1248 Exp[2 Pi I 4/60] + 208 Exp[2 Pi I 5/60] + -1248 Exp[2 Pi I 6/60] + 416 Exp[2 Pi I 7/60] + 1248 Exp[2 Pi I 8/60] + 2496 Exp[2 Pi I 10/60] + -416 Exp[2 Pi I 13/60] + 1248 Exp[2 Pi I 14/60] + -208 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-1430 + -1430 Exp[2 Pi I 2/60] + 1430 Exp[2 Pi I 4/60] + -3432 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 6/60] + -2860 Exp[2 Pi I 7/60] + 1430 Exp[2 Pi I 8/60] + -286 Exp[2 Pi I 10/60] + 2860 Exp[2 Pi I 13/60] + -1430 Exp[2 Pi I 14/60] + 3432 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> (2860 Exp[2 Pi I/12] + -2860 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|
                  "e" -> (-1430 + -1430 Exp[2 Pi I 2/60] + 1430 Exp[2 Pi I 4/60] + 3432 Exp[2 Pi I 5/60] + 1430 Exp[2 Pi I 6/60] + 2860 Exp[2 Pi I 7/60] + 1430 Exp[2 Pi I 8/60] + -286 Exp[2 Pi I 10/60] + -2860 Exp[2 Pi I 13/60] + -1430 Exp[2 Pi I 14/60] + -3432 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (3744 + 1248 Exp[2 Pi I 2/60] + 1248 Exp[2 Pi I 4/60] + 208 Exp[2 Pi I 5/60] + 1248 Exp[2 Pi I 6/60] + 416 Exp[2 Pi I 7/60] + -1248 Exp[2 Pi I 8/60] + -2496 Exp[2 Pi I 10/60] + -416 Exp[2 Pi I 13/60] + -1248 Exp[2 Pi I 14/60] + -208 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (364 + 364 Exp[2 Pi I 2/60] + -364 Exp[2 Pi I 4/60] + -1456 Exp[2 Pi I 5/60] + -364 Exp[2 Pi I 6/60] + 728 Exp[2 Pi I 7/60] + -364 Exp[2 Pi I 8/60] + -1092 Exp[2 Pi I 10/60] + -728 Exp[2 Pi I 13/60] + 364 Exp[2 Pi I 14/60] + 1456 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-2016 + 224 Exp[2 Pi I 2/60] + 224 Exp[2 Pi I 4/60] + 504 Exp[2 Pi I 5/60] + 224 Exp[2 Pi I 6/60] + -224 Exp[2 Pi I 8/60] + 896 Exp[2 Pi I 10/60] + -224 Exp[2 Pi I 14/60] + -504 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (380 + 380 Exp[2 Pi I 2/60] + -380 Exp[2 Pi I 4/60] + -400 Exp[2 Pi I 5/60] + -380 Exp[2 Pi I 6/60] + -760 Exp[2 Pi I 7/60] + -380 Exp[2 Pi I 8/60] + -180 Exp[2 Pi I 10/60] + 760 Exp[2 Pi I 13/60] + 380 Exp[2 Pi I 14/60] + 400 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (288 + 96 Exp[2 Pi I 2/60] + 96 Exp[2 Pi I 4/60] + 176 Exp[2 Pi I 5/60] + 96 Exp[2 Pi I 6/60] + 352 Exp[2 Pi I 7/60] + -96 Exp[2 Pi I 8/60] + -192 Exp[2 Pi I 10/60] + -352 Exp[2 Pi I 13/60] + -96 Exp[2 Pi I 14/60] + -176 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-85 + -85 Exp[2 Pi I 2/60] + 85 Exp[2 Pi I 4/60] + -108 Exp[2 Pi I 5/60] + 85 Exp[2 Pi I 6/60] + -170 Exp[2 Pi I 7/60] + 85 Exp[2 Pi I 8/60] + 31 Exp[2 Pi I 10/60] + 170 Exp[2 Pi I 13/60] + -85 Exp[2 Pi I 14/60] + 108 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-144 + 16 Exp[2 Pi I 2/60] + 16 Exp[2 Pi I 4/60] + -14 Exp[2 Pi I 5/60] + 16 Exp[2 Pi I 6/60] + -16 Exp[2 Pi I 8/60] + 64 Exp[2 Pi I 10/60] + -16 Exp[2 Pi I 14/60] + 14 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (3 + 3 Exp[2 Pi I 2/60] + -3 Exp[2 Pi I 4/60] + 12 Exp[2 Pi I 5/60] + -3 Exp[2 Pi I 6/60] + -6 Exp[2 Pi I 7/60] + -3 Exp[2 Pi I 8/60] + -9 Exp[2 Pi I 10/60] + 6 Exp[2 Pi I 13/60] + 3 Exp[2 Pi I 14/60] + -12 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 3, "m" -> -10|>,
                <|"e" -> (38 + 76 Exp[2 Pi I 2/5] + 76 Exp[2 Pi I 3/5]), "m" -> -8|>,
                <|"e" -> -57, "m" -> -6|>,
                <|"e" -> (456 + 912 Exp[2 Pi I 2/5] + 912 Exp[2 Pi I 3/5]), "m" -> -4|>,
                <|"e" -> -1482, "m" -> -2|>,
                <|"e" -> (-988 + -1976 Exp[2 Pi I 2/5] + -1976 Exp[2 Pi I 3/5]), "m" -> 0|>,
                <|"e" -> -1482, "m" -> 2|>,
                <|"e" -> (456 + 912 Exp[2 Pi I 2/5] + 912 Exp[2 Pi I 3/5]), "m" -> 4|>,
                <|"e" -> -57, "m" -> 6|>,
                <|"e" -> (38 + 76 Exp[2 Pi I 2/5] + 76 Exp[2 Pi I 3/5]), "m" -> 8|>,
                <|"e" -> 3, "m" -> 10|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-32 Exp[2 Pi I 3/20] + 91 Exp[2 Pi I 5/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|"e" -> 627 Exp[2 Pi I/4], "m" -> -7|>,
                <|"e" -> 2508 Exp[2 Pi I/4], "m" -> -5|>,
                <|
                  "e" -> (3648 Exp[2 Pi I 3/20] + 3420 Exp[2 Pi I 5/20] + 3648 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (7904 Exp[2 Pi I 3/20] + -14326 Exp[2 Pi I 5/20] + 7904 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (7904 Exp[2 Pi I 3/20] + -14326 Exp[2 Pi I 5/20] + 7904 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (3648 Exp[2 Pi I 3/20] + 3420 Exp[2 Pi I 5/20] + 3648 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 2508 Exp[2 Pi I/4], "m" -> 5|>,
                <|"e" -> 627 Exp[2 Pi I/4], "m" -> 7|>,
                <|
                  "e" -> (-32 Exp[2 Pi I 3/20] + 91 Exp[2 Pi I 5/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-59 + 32 Exp[2 Pi I 2/5] + 32 Exp[2 Pi I 3/5]), "m" -> -9|>,
                <|"e" -> 627, "m" -> -7|>,
                <|"e" -> -2508, "m" -> -5|>,
                <|"e" -> (7068 + 3648 Exp[2 Pi I 2/5] + 3648 Exp[2 Pi I 3/5]), "m" -> -3|>,
                <|"e" -> (6422 + -7904 Exp[2 Pi I 2/5] + -7904 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (-6422 + 7904 Exp[2 Pi I 2/5] + 7904 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> (-7068 + -3648 Exp[2 Pi I 2/5] + -3648 Exp[2 Pi I 3/5]), "m" -> 3|>,
                <|"e" -> 2508, "m" -> 5|>,
                <|"e" -> -627, "m" -> 7|>,
                <|"e" -> (59 + -32 Exp[2 Pi I 2/5] + -32 Exp[2 Pi I 3/5]), "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 15 Exp[2 Pi I/4], "m" -> -10|>,
                <|
                  "e" -> (-304 Exp[2 Pi I 3/20] + 152 Exp[2 Pi I 5/20] + -304 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|"e" -> -171 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-1824 Exp[2 Pi I 3/20] + 912 Exp[2 Pi I 5/20] + -1824 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|"e" -> -1482 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> 1482 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (1824 Exp[2 Pi I 3/20] + -912 Exp[2 Pi I 5/20] + 1824 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|"e" -> 171 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (304 Exp[2 Pi I 3/20] + -152 Exp[2 Pi I 5/20] + 304 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> 10|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (364 Exp[2 Pi I 3/20] + -577 Exp[2 Pi I 5/20] + 364 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (1628 Exp[2 Pi I 3/20] + -2361 Exp[2 Pi I 5/20] + 1628 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|"e" -> 1292 Exp[2 Pi I/4], "m" -> -5|>,
                <|
                  "e" -> (-1632 Exp[2 Pi I 3/20] + -68 Exp[2 Pi I 5/20] + -1632 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (26520 Exp[2 Pi I 3/20] + -36686 Exp[2 Pi I 5/20] + 26520 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (26520 Exp[2 Pi I 3/20] + -36686 Exp[2 Pi I 5/20] + 26520 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-1632 Exp[2 Pi I 3/20] + -68 Exp[2 Pi I 5/20] + -1632 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|"e" -> 1292 Exp[2 Pi I/4], "m" -> 5|>,
                <|
                  "e" -> (1628 Exp[2 Pi I 3/20] + -2361 Exp[2 Pi I 5/20] + 1628 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (364 Exp[2 Pi I 3/20] + -577 Exp[2 Pi I 5/20] + 364 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (471 + -748 Exp[2 Pi I 2/5] + -748 Exp[2 Pi I 3/5]), "m" -> -9|>,
                <|"e" -> (-2095 + 3068 Exp[2 Pi I 2/5] + 3068 Exp[2 Pi I 3/5]), "m" -> -7|>,
                <|"e" -> (-68 + 1632 Exp[2 Pi I 2/5] + 1632 Exp[2 Pi I 3/5]), "m" -> -5|>,
                <|"e" -> 1972, "m" -> -3|>,
                <|"e" -> (34034 + -47736 Exp[2 Pi I 2/5] + -47736 Exp[2 Pi I 3/5]), "m" -> -1|>,
                <|"e" -> (-34034 + 47736 Exp[2 Pi I 2/5] + 47736 Exp[2 Pi I 3/5]), "m" -> 1|>,
                <|"e" -> -1972, "m" -> 3|>,
                <|"e" -> (68 + -1632 Exp[2 Pi I 2/5] + -1632 Exp[2 Pi I 3/5]), "m" -> 5|>,
                <|"e" -> (2095 + -3068 Exp[2 Pi I 2/5] + -3068 Exp[2 Pi I 3/5]), "m" -> 7|>,
                <|"e" -> (-471 + 748 Exp[2 Pi I 2/5] + 748 Exp[2 Pi I 3/5]), "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 15 Exp[2 Pi I/4], "m" -> -10|>,
                <|
                  "e" -> (-16 Exp[2 Pi I 3/20] + 8 Exp[2 Pi I 5/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|"e" -> 1717 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (2720 Exp[2 Pi I 3/20] + -1360 Exp[2 Pi I 5/20] + 2720 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|"e" -> 3094 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> -3094 Exp[2 Pi I/4], "m" -> 2|>,
                <|
                  "e" -> (-2720 Exp[2 Pi I 3/20] + 1360 Exp[2 Pi I 5/20] + -2720 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|"e" -> -1717 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (16 Exp[2 Pi I 3/20] + -8 Exp[2 Pi I 5/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> 10|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "G",
          "dim" -> 4,
          "from" -> <|"irrep" -> "Gg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (10 + -5 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + 10 Exp[2 Pi I 4/20] + -10 Exp[2 Pi I 5/20] + 5 Exp[2 Pi I 7/20]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (-10 + -38 Exp[2 Pi I/20] + 40 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + -10 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (16 Exp[2 Pi I/20] + 110 Exp[2 Pi I 2/20] + -32 Exp[2 Pi I 3/20] + 48 Exp[2 Pi I 5/20] + -24 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (378 + -438 Exp[2 Pi I/20] + -264 Exp[2 Pi I 2/20] + -30 Exp[2 Pi I 3/20] + 378 Exp[2 Pi I 4/20] + -408 Exp[2 Pi I 5/20] + 204 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-190 + 95 Exp[2 Pi I 2/20] + -946 Exp[2 Pi I 3/20] + -190 Exp[2 Pi I 4/20] + 946 Exp[2 Pi I 5/20] + -473 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (568 + 904 Exp[2 Pi I/20] + -704 Exp[2 Pi I 2/20] + 168 Exp[2 Pi I 3/20] + 568 Exp[2 Pi I 4/20] + 736 Exp[2 Pi I 5/20] + -368 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (864 Exp[2 Pi I/20] + 1320 Exp[2 Pi I 2/20] + -1728 Exp[2 Pi I 3/20] + 2592 Exp[2 Pi I 5/20] + -1296 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-3224 + 1832 Exp[2 Pi I/20] + -128 Exp[2 Pi I 2/20] + -696 Exp[2 Pi I 3/20] + -3224 Exp[2 Pi I 4/20] + 2528 Exp[2 Pi I 5/20] + -1264 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-4940 + 2470 Exp[2 Pi I 2/20] + 1508 Exp[2 Pi I 3/20] + -4940 Exp[2 Pi I 4/20] + -1508 Exp[2 Pi I 5/20] + 754 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1716 + 2860 Exp[2 Pi I/20] + -2288 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 3/20] + 1716 Exp[2 Pi I 4/20] + 2288 Exp[2 Pi I 5/20] + -1144 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> 2860 Exp[2 Pi I 3/5], "m" -> 0|>,
                <|
                  "e" -> (-1716 + 2860 Exp[2 Pi I/20] + 2288 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 3/20] + -1716 Exp[2 Pi I 4/20] + 2288 Exp[2 Pi I 5/20] + -1144 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-4940 + 2470 Exp[2 Pi I 2/20] + -1508 Exp[2 Pi I 3/20] + -4940 Exp[2 Pi I 4/20] + 1508 Exp[2 Pi I 5/20] + -754 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (3224 + 1832 Exp[2 Pi I/20] + 128 Exp[2 Pi I 2/20] + -696 Exp[2 Pi I 3/20] + 3224 Exp[2 Pi I 4/20] + 2528 Exp[2 Pi I 5/20] + -1264 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-864 Exp[2 Pi I/20] + 1320 Exp[2 Pi I 2/20] + 1728 Exp[2 Pi I 3/20] + -2592 Exp[2 Pi I 5/20] + 1296 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-568 + 904 Exp[2 Pi I/20] + 704 Exp[2 Pi I 2/20] + 168 Exp[2 Pi I 3/20] + -568 Exp[2 Pi I 4/20] + 736 Exp[2 Pi I 5/20] + -368 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-190 + 95 Exp[2 Pi I 2/20] + 946 Exp[2 Pi I 3/20] + -190 Exp[2 Pi I 4/20] + -946 Exp[2 Pi I 5/20] + 473 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-378 + -438 Exp[2 Pi I/20] + 264 Exp[2 Pi I 2/20] + -30 Exp[2 Pi I 3/20] + -378 Exp[2 Pi I 4/20] + -408 Exp[2 Pi I 5/20] + 204 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-16 Exp[2 Pi I/20] + 110 Exp[2 Pi I 2/20] + 32 Exp[2 Pi I 3/20] + -48 Exp[2 Pi I 5/20] + 24 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (10 + -38 Exp[2 Pi I/20] + -40 Exp[2 Pi I 2/20] + -14 Exp[2 Pi I 3/20] + 10 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + 12 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (10 + -5 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + 10 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 7/20]),
                  "m" -> 10
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-5 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -5 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + -5 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + -5 Exp[2 Pi I 7/20]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (-16 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + 40 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (-8 Exp[2 Pi I/20] + -24 Exp[2 Pi I 3/20] + -110 Exp[2 Pi I 4/20] + -24 Exp[2 Pi I 5/20] + -8 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (144 Exp[2 Pi I/20] + 378 Exp[2 Pi I 2/20] + -174 Exp[2 Pi I 3/20] + -264 Exp[2 Pi I 4/20] + -174 Exp[2 Pi I 5/20] + 378 Exp[2 Pi I 6/20] + 144 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (473 Exp[2 Pi I/20] + 190 Exp[2 Pi I 2/20] + 473 Exp[2 Pi I 3/20] + -95 Exp[2 Pi I 4/20] + 473 Exp[2 Pi I 5/20] + 190 Exp[2 Pi I 6/20] + 473 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-32 Exp[2 Pi I/20] + 568 Exp[2 Pi I 2/20] + 200 Exp[2 Pi I 3/20] + -704 Exp[2 Pi I 4/20] + 200 Exp[2 Pi I 5/20] + 568 Exp[2 Pi I 6/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-432 Exp[2 Pi I/20] + -1296 Exp[2 Pi I 3/20] + -1320 Exp[2 Pi I 4/20] + -1296 Exp[2 Pi I 5/20] + -432 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-2656 Exp[2 Pi I/20] + -3224 Exp[2 Pi I 2/20] + 1960 Exp[2 Pi I 3/20] + -128 Exp[2 Pi I 4/20] + 1960 Exp[2 Pi I 5/20] + -3224 Exp[2 Pi I 6/20] + -2656 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-754 Exp[2 Pi I/20] + 4940 Exp[2 Pi I 2/20] + -754 Exp[2 Pi I 3/20] + -2470 Exp[2 Pi I 4/20] + -754 Exp[2 Pi I 5/20] + 4940 Exp[2 Pi I 6/20] + -754 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1716 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 3/20] + -2288 Exp[2 Pi I 4/20] + 572 Exp[2 Pi I 5/20] + 1716 Exp[2 Pi I 6/20]),
                  "m" -> -1
                |>,
                <|"e" -> 2860 Exp[2 Pi I/5], "m" -> 0|>,
                <|
                  "e" -> (-1716 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 3/20] + 2288 Exp[2 Pi I 4/20] + 572 Exp[2 Pi I 5/20] + -1716 Exp[2 Pi I 6/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (754 Exp[2 Pi I/20] + 4940 Exp[2 Pi I 2/20] + 754 Exp[2 Pi I 3/20] + -2470 Exp[2 Pi I 4/20] + 754 Exp[2 Pi I 5/20] + 4940 Exp[2 Pi I 6/20] + 754 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-2656 Exp[2 Pi I/20] + 3224 Exp[2 Pi I 2/20] + 1960 Exp[2 Pi I 3/20] + 128 Exp[2 Pi I 4/20] + 1960 Exp[2 Pi I 5/20] + 3224 Exp[2 Pi I 6/20] + -2656 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (432 Exp[2 Pi I/20] + 1296 Exp[2 Pi I 3/20] + -1320 Exp[2 Pi I 4/20] + 1296 Exp[2 Pi I 5/20] + 432 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-32 Exp[2 Pi I/20] + -568 Exp[2 Pi I 2/20] + 200 Exp[2 Pi I 3/20] + 704 Exp[2 Pi I 4/20] + 200 Exp[2 Pi I 5/20] + -568 Exp[2 Pi I 6/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-473 Exp[2 Pi I/20] + 190 Exp[2 Pi I 2/20] + -473 Exp[2 Pi I 3/20] + -95 Exp[2 Pi I 4/20] + -473 Exp[2 Pi I 5/20] + 190 Exp[2 Pi I 6/20] + -473 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (144 Exp[2 Pi I/20] + -378 Exp[2 Pi I 2/20] + -174 Exp[2 Pi I 3/20] + 264 Exp[2 Pi I 4/20] + -174 Exp[2 Pi I 5/20] + -378 Exp[2 Pi I 6/20] + 144 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (8 Exp[2 Pi I/20] + 24 Exp[2 Pi I 3/20] + -110 Exp[2 Pi I 4/20] + 24 Exp[2 Pi I 5/20] + 8 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-16 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + 2 Exp[2 Pi I 3/20] + -40 Exp[2 Pi I 4/20] + 2 Exp[2 Pi I 5/20] + 10 Exp[2 Pi I 6/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (5 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + 5 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 4/20] + 5 Exp[2 Pi I 5/20] + -10 Exp[2 Pi I 6/20] + 5 Exp[2 Pi I 7/20]),
                  "m" -> 10
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-10 + 5 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -10 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 6/20] + -10 Exp[2 Pi I 7/20]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (-10 + 16 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + -32 Exp[2 Pi I 3/20] + 18 Exp[2 Pi I 5/20] + -30 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (8 Exp[2 Pi I/20] + -16 Exp[2 Pi I 3/20] + -16 Exp[2 Pi I 5/20] + 110 Exp[2 Pi I 6/20] + -32 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (378 + -144 Exp[2 Pi I/20] + -378 Exp[2 Pi I 2/20] + 288 Exp[2 Pi I 3/20] + -318 Exp[2 Pi I 5/20] + -114 Exp[2 Pi I 6/20] + -30 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (190 + -473 Exp[2 Pi I/20] + -190 Exp[2 Pi I 2/20] + 946 Exp[2 Pi I 3/20] + -95 Exp[2 Pi I 6/20] + 946 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (568 + 32 Exp[2 Pi I/20] + -568 Exp[2 Pi I 2/20] + -64 Exp[2 Pi I 3/20] + 232 Exp[2 Pi I 5/20] + 136 Exp[2 Pi I 6/20] + 168 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (432 Exp[2 Pi I/20] + -864 Exp[2 Pi I 3/20] + -864 Exp[2 Pi I 5/20] + 1320 Exp[2 Pi I 6/20] + -1728 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-3224 + 2656 Exp[2 Pi I/20] + 3224 Exp[2 Pi I 2/20] + -5312 Exp[2 Pi I 3/20] + 4616 Exp[2 Pi I 5/20] + 3352 Exp[2 Pi I 6/20] + -696 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (4940 + 754 Exp[2 Pi I/20] + -4940 Exp[2 Pi I 2/20] + -1508 Exp[2 Pi I 3/20] + -2470 Exp[2 Pi I 6/20] + -1508 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (1716 + -1716 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 5/20] + 572 Exp[2 Pi I 6/20] + 572 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-2860 + -2860 Exp[2 Pi I/5] + -2860 Exp[2 Pi I 2/5] + -2860 Exp[2 Pi I 3/5]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-1716 + 1716 Exp[2 Pi I 2/20] + 572 Exp[2 Pi I 5/20] + -572 Exp[2 Pi I 6/20] + 572 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (4940 + -754 Exp[2 Pi I/20] + -4940 Exp[2 Pi I 2/20] + 1508 Exp[2 Pi I 3/20] + -2470 Exp[2 Pi I 6/20] + 1508 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (3224 + 2656 Exp[2 Pi I/20] + -3224 Exp[2 Pi I 2/20] + -5312 Exp[2 Pi I 3/20] + 4616 Exp[2 Pi I 5/20] + -3352 Exp[2 Pi I 6/20] + -696 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-432 Exp[2 Pi I/20] + 864 Exp[2 Pi I 3/20] + 864 Exp[2 Pi I 5/20] + 1320 Exp[2 Pi I 6/20] + 1728 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-568 + 32 Exp[2 Pi I/20] + 568 Exp[2 Pi I 2/20] + -64 Exp[2 Pi I 3/20] + 232 Exp[2 Pi I 5/20] + -136 Exp[2 Pi I 6/20] + 168 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (190 + 473 Exp[2 Pi I/20] + -190 Exp[2 Pi I 2/20] + -946 Exp[2 Pi I 3/20] + -95 Exp[2 Pi I 6/20] + -946 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-378 + -144 Exp[2 Pi I/20] + 378 Exp[2 Pi I 2/20] + 288 Exp[2 Pi I 3/20] + -318 Exp[2 Pi I 5/20] + 114 Exp[2 Pi I 6/20] + -30 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-8 Exp[2 Pi I/20] + 16 Exp[2 Pi I 3/20] + 16 Exp[2 Pi I 5/20] + 110 Exp[2 Pi I 6/20] + 32 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (10 + 16 Exp[2 Pi I/20] + -10 Exp[2 Pi I 2/20] + -32 Exp[2 Pi I 3/20] + 18 Exp[2 Pi I 5/20] + 30 Exp[2 Pi I 6/20] + -14 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (-10 + -5 Exp[2 Pi I/20] + 10 Exp[2 Pi I 2/20] + 10 Exp[2 Pi I 3/20] + 5 Exp[2 Pi I 6/20] + 10 Exp[2 Pi I 7/20]),
                  "m" -> 10
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (5 + 5 Exp[2 Pi I 2/20] + 5 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + -10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + 10 Exp[2 Pi I 7/20]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (30 + 38 Exp[2 Pi I/20] + -40 Exp[2 Pi I 2/20] + -26 Exp[2 Pi I 3/20] + 40 Exp[2 Pi I 4/20] + 14 Exp[2 Pi I 5/20] + -30 Exp[2 Pi I 6/20] + -52 Exp[2 Pi I 7/20]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (110 + -16 Exp[2 Pi I/20] + -110 Exp[2 Pi I 2/20] + -8 Exp[2 Pi I 3/20] + 110 Exp[2 Pi I 4/20] + 32 Exp[2 Pi I 5/20] + -110 Exp[2 Pi I 6/20] + -16 Exp[2 Pi I 7/20]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (114 + 438 Exp[2 Pi I/20] + 264 Exp[2 Pi I 2/20] + -234 Exp[2 Pi I 3/20] + -264 Exp[2 Pi I 4/20] + 30 Exp[2 Pi I 5/20] + -114 Exp[2 Pi I 6/20] + -468 Exp[2 Pi I 7/20]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-95 + -95 Exp[2 Pi I 2/20] + -473 Exp[2 Pi I 3/20] + 95 Exp[2 Pi I 4/20] + 946 Exp[2 Pi I 5/20] + 95 Exp[2 Pi I 6/20] + -946 Exp[2 Pi I 7/20]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-136 + -904 Exp[2 Pi I/20] + 704 Exp[2 Pi I 2/20] + 536 Exp[2 Pi I 3/20] + -704 Exp[2 Pi I 4/20] + -168 Exp[2 Pi I 5/20] + 136 Exp[2 Pi I 6/20] + 1072 Exp[2 Pi I 7/20]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (1320 + -864 Exp[2 Pi I/20] + -1320 Exp[2 Pi I 2/20] + -432 Exp[2 Pi I 3/20] + 1320 Exp[2 Pi I 4/20] + 1728 Exp[2 Pi I 5/20] + -1320 Exp[2 Pi I 6/20] + -864 Exp[2 Pi I 7/20]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-3352 + -1832 Exp[2 Pi I/20] + 128 Exp[2 Pi I 2/20] + 568 Exp[2 Pi I 3/20] + -128 Exp[2 Pi I 4/20] + 696 Exp[2 Pi I 5/20] + 3352 Exp[2 Pi I 6/20] + 1136 Exp[2 Pi I 7/20]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-2470 + -2470 Exp[2 Pi I 2/20] + 754 Exp[2 Pi I 3/20] + 2470 Exp[2 Pi I 4/20] + -1508 Exp[2 Pi I 5/20] + 2470 Exp[2 Pi I 6/20] + 1508 Exp[2 Pi I 7/20]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-572 + -2860 Exp[2 Pi I/20] + 2288 Exp[2 Pi I 2/20] + 1716 Exp[2 Pi I 3/20] + -2288 Exp[2 Pi I 4/20] + -572 Exp[2 Pi I 5/20] + 572 Exp[2 Pi I 6/20] + 3432 Exp[2 Pi I 7/20]),
                  "m" -> -1
                |>,
                <|"e" -> 2860 Exp[2 Pi I 2/5], "m" -> 0|>,
                <|
                  "e" -> (572 + -2860 Exp[2 Pi I/20] + -2288 Exp[2 Pi I 2/20] + 1716 Exp[2 Pi I 3/20] + 2288 Exp[2 Pi I 4/20] + -572 Exp[2 Pi I 5/20] + -572 Exp[2 Pi I 6/20] + 3432 Exp[2 Pi I 7/20]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-2470 + -2470 Exp[2 Pi I 2/20] + -754 Exp[2 Pi I 3/20] + 2470 Exp[2 Pi I 4/20] + 1508 Exp[2 Pi I 5/20] + 2470 Exp[2 Pi I 6/20] + -1508 Exp[2 Pi I 7/20]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (3352 + -1832 Exp[2 Pi I/20] + -128 Exp[2 Pi I 2/20] + 568 Exp[2 Pi I 3/20] + 128 Exp[2 Pi I 4/20] + 696 Exp[2 Pi I 5/20] + -3352 Exp[2 Pi I 6/20] + 1136 Exp[2 Pi I 7/20]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (1320 + 864 Exp[2 Pi I/20] + -1320 Exp[2 Pi I 2/20] + 432 Exp[2 Pi I 3/20] + 1320 Exp[2 Pi I 4/20] + -1728 Exp[2 Pi I 5/20] + -1320 Exp[2 Pi I 6/20] + 864 Exp[2 Pi I 7/20]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (136 + -904 Exp[2 Pi I/20] + -704 Exp[2 Pi I 2/20] + 536 Exp[2 Pi I 3/20] + 704 Exp[2 Pi I 4/20] + -168 Exp[2 Pi I 5/20] + -136 Exp[2 Pi I 6/20] + 1072 Exp[2 Pi I 7/20]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-95 + -95 Exp[2 Pi I 2/20] + 473 Exp[2 Pi I 3/20] + 95 Exp[2 Pi I 4/20] + -946 Exp[2 Pi I 5/20] + 95 Exp[2 Pi I 6/20] + 946 Exp[2 Pi I 7/20]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-114 + 438 Exp[2 Pi I/20] + -264 Exp[2 Pi I 2/20] + -234 Exp[2 Pi I 3/20] + 264 Exp[2 Pi I 4/20] + 30 Exp[2 Pi I 5/20] + 114 Exp[2 Pi I 6/20] + -468 Exp[2 Pi I 7/20]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (110 + 16 Exp[2 Pi I/20] + -110 Exp[2 Pi I 2/20] + 8 Exp[2 Pi I 3/20] + 110 Exp[2 Pi I 4/20] + -32 Exp[2 Pi I 5/20] + -110 Exp[2 Pi I 6/20] + 16 Exp[2 Pi I 7/20]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-30 + 38 Exp[2 Pi I/20] + 40 Exp[2 Pi I 2/20] + -26 Exp[2 Pi I 3/20] + -40 Exp[2 Pi I 4/20] + 14 Exp[2 Pi I 5/20] + 30 Exp[2 Pi I 6/20] + -52 Exp[2 Pi I 7/20]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (5 + 5 Exp[2 Pi I 2/20] + -5 Exp[2 Pi I 3/20] + -5 Exp[2 Pi I 4/20] + 10 Exp[2 Pi I 5/20] + -5 Exp[2 Pi I 6/20] + -10 Exp[2 Pi I 7/20]),
                  "m" -> 10
                |>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (-260 + -376 Exp[2 Pi I/60] + -205 Exp[2 Pi I 2/60] + 410 Exp[2 Pi I 4/60] + 718 Exp[2 Pi I 5/60] + 410 Exp[2 Pi I 6/60] + 376 Exp[2 Pi I 7/60] + 205 Exp[2 Pi I 8/60] + 376 Exp[2 Pi I 9/60] + 150 Exp[2 Pi I 10/60] + 376 Exp[2 Pi I 11/60] + -376 Exp[2 Pi I 13/60] + -410 Exp[2 Pi I 14/60] + -376 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|"e" -> -1600 Exp[2 Pi I/4], "m" -> -9|>,
                <|
                  "e" -> (100 + -840 Exp[2 Pi I/60] + -1550 Exp[2 Pi I 2/60] + 3100 Exp[2 Pi I 4/60] + 8780 Exp[2 Pi I 5/60] + 3100 Exp[2 Pi I 6/60] + 840 Exp[2 Pi I 7/60] + 1550 Exp[2 Pi I 8/60] + 840 Exp[2 Pi I 9/60] + 3200 Exp[2 Pi I 10/60] + 840 Exp[2 Pi I 11/60] + -840 Exp[2 Pi I 13/60] + -3100 Exp[2 Pi I 14/60] + -840 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-4800 + 3840 Exp[2 Pi I/60] + 10560 Exp[2 Pi I 5/60] + -3840 Exp[2 Pi I 9/60] + -2880 Exp[2 Pi I 10/60] + -3840 Exp[2 Pi I 11/60] + -8640 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (13100 + 31400 Exp[2 Pi I/60] + 2455 Exp[2 Pi I 2/60] + -4910 Exp[2 Pi I 4/60] + -26170 Exp[2 Pi I 5/60] + -4910 Exp[2 Pi I 6/60] + -31400 Exp[2 Pi I 7/60] + -2455 Exp[2 Pi I 8/60] + -31400 Exp[2 Pi I 9/60] + 8190 Exp[2 Pi I 10/60] + -31400 Exp[2 Pi I 11/60] + 31400 Exp[2 Pi I 13/60] + 4910 Exp[2 Pi I 14/60] + 31400 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (33344 + -5376 Exp[2 Pi I 2/60] + 14336 Exp[2 Pi I 4/60] + -9856 Exp[2 Pi I 5/60] + 14336 Exp[2 Pi I 6/60] + -19712 Exp[2 Pi I 7/60] + 5376 Exp[2 Pi I 8/60] + 74688 Exp[2 Pi I 10/60] + 19712 Exp[2 Pi I 13/60] + -14336 Exp[2 Pi I 14/60] + 42496 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-4560 + 63840 Exp[2 Pi I/60] + 11160 Exp[2 Pi I 2/60] + -22320 Exp[2 Pi I 4/60] + -120240 Exp[2 Pi I 5/60] + -22320 Exp[2 Pi I 6/60] + -63840 Exp[2 Pi I 7/60] + -11160 Exp[2 Pi I 8/60] + -63840 Exp[2 Pi I 9/60] + -26880 Exp[2 Pi I 10/60] + -63840 Exp[2 Pi I 11/60] + 63840 Exp[2 Pi I 13/60] + 22320 Exp[2 Pi I 14/60] + 63840 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-30400 + 44800 Exp[2 Pi I/60] + 32000 Exp[2 Pi I 2/60] + -51200 Exp[2 Pi I 4/60] + 28800 Exp[2 Pi I 5/60] + -51200 Exp[2 Pi I 6/60] + -32000 Exp[2 Pi I 8/60] + -44800 Exp[2 Pi I 9/60] + -59200 Exp[2 Pi I 10/60] + -44800 Exp[2 Pi I 11/60] + 51200 Exp[2 Pi I 14/60] + -6400 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-100040 + -109360 Exp[2 Pi I/60] + -18890 Exp[2 Pi I 2/60] + 37780 Exp[2 Pi I 4/60] + 237500 Exp[2 Pi I 5/60] + 37780 Exp[2 Pi I 6/60] + 109360 Exp[2 Pi I 7/60] + 18890 Exp[2 Pi I 8/60] + 109360 Exp[2 Pi I 9/60] + -62260 Exp[2 Pi I 10/60] + 109360 Exp[2 Pi I 11/60] + -109360 Exp[2 Pi I 13/60] + -37780 Exp[2 Pi I 14/60] + -109360 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (96320 + 84480 Exp[2 Pi I 2/60] + -225280 Exp[2 Pi I 4/60] + -31360 Exp[2 Pi I 5/60] + -225280 Exp[2 Pi I 6/60] + -62720 Exp[2 Pi I 7/60] + -84480 Exp[2 Pi I 8/60] + -139840 Exp[2 Pi I 10/60] + 62720 Exp[2 Pi I 13/60] + 225280 Exp[2 Pi I 14/60] + 42880 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (57816 + 186384 Exp[2 Pi I/60] + -3476 Exp[2 Pi I 2/60] + 6952 Exp[2 Pi I 4/60] + 131208 Exp[2 Pi I 5/60] + 6952 Exp[2 Pi I 6/60] + -186384 Exp[2 Pi I 7/60] + 3476 Exp[2 Pi I 8/60] + -186384 Exp[2 Pi I 9/60] + 64768 Exp[2 Pi I 10/60] + -186384 Exp[2 Pi I 11/60] + 186384 Exp[2 Pi I 13/60] + -6952 Exp[2 Pi I 14/60] + 186384 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (85440 + 62720 Exp[2 Pi I/60] + 140800 Exp[2 Pi I 2/60] + -225280 Exp[2 Pi I 4/60] + 11520 Exp[2 Pi I 5/60] + -225280 Exp[2 Pi I 6/60] + -140800 Exp[2 Pi I 8/60] + -62720 Exp[2 Pi I 9/60] + -128960 Exp[2 Pi I 10/60] + -62720 Exp[2 Pi I 11/60] + 225280 Exp[2 Pi I 14/60] + 19840 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-3080 + -113840 Exp[2 Pi I/60] + -27850 Exp[2 Pi I 2/60] + 55700 Exp[2 Pi I 4/60] + 184540 Exp[2 Pi I 5/60] + 55700 Exp[2 Pi I 6/60] + 113840 Exp[2 Pi I 7/60] + 27850 Exp[2 Pi I 8/60] + 113840 Exp[2 Pi I 9/60] + 52620 Exp[2 Pi I 10/60] + 113840 Exp[2 Pi I 11/60] + -113840 Exp[2 Pi I 13/60] + -55700 Exp[2 Pi I 14/60] + -113840 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-8000 + 19200 Exp[2 Pi I 2/60] + -51200 Exp[2 Pi I 4/60] + -22400 Exp[2 Pi I 5/60] + -51200 Exp[2 Pi I 6/60] + -44800 Exp[2 Pi I 7/60] + -19200 Exp[2 Pi I 8/60] + -81600 Exp[2 Pi I 10/60] + 44800 Exp[2 Pi I 13/60] + 51200 Exp[2 Pi I 14/60] + 51200 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (49200 + 65760 Exp[2 Pi I/60] + 7320 Exp[2 Pi I 2/60] + -14640 Exp[2 Pi I 4/60] + -91440 Exp[2 Pi I 5/60] + -14640 Exp[2 Pi I 6/60] + -65760 Exp[2 Pi I 7/60] + -7320 Exp[2 Pi I 8/60] + -65760 Exp[2 Pi I 9/60] + 34560 Exp[2 Pi I 10/60] + -65760 Exp[2 Pi I 11/60] + 65760 Exp[2 Pi I 13/60] + 14640 Exp[2 Pi I 14/60] + 65760 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (60352 + 19712 Exp[2 Pi I/60] + -8960 Exp[2 Pi I 2/60] + 14336 Exp[2 Pi I 4/60] + 32640 Exp[2 Pi I 5/60] + 14336 Exp[2 Pi I 6/60] + 8960 Exp[2 Pi I 8/60] + -19712 Exp[2 Pi I 9/60] + 47680 Exp[2 Pi I 10/60] + -19712 Exp[2 Pi I 11/60] + -14336 Exp[2 Pi I 14/60] + -22784 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (14540 + 32680 Exp[2 Pi I/60] + 5015 Exp[2 Pi I 2/60] + -10030 Exp[2 Pi I 4/60] + -25610 Exp[2 Pi I 5/60] + -10030 Exp[2 Pi I 6/60] + -32680 Exp[2 Pi I 7/60] + -5015 Exp[2 Pi I 8/60] + -32680 Exp[2 Pi I 9/60] + 4510 Exp[2 Pi I 10/60] + -32680 Exp[2 Pi I 11/60] + 32680 Exp[2 Pi I 13/60] + 10030 Exp[2 Pi I 14/60] + 32680 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-2880 + -1920 Exp[2 Pi I 5/60] + -3840 Exp[2 Pi I 7/60] + -4800 Exp[2 Pi I 10/60] + 3840 Exp[2 Pi I 13/60] + 12480 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-1180 + -1800 Exp[2 Pi I/60] + 370 Exp[2 Pi I 2/60] + -740 Exp[2 Pi I 4/60] + 7180 Exp[2 Pi I 5/60] + -740 Exp[2 Pi I 6/60] + 1800 Exp[2 Pi I 7/60] + -370 Exp[2 Pi I 8/60] + 1800 Exp[2 Pi I 9/60] + -1920 Exp[2 Pi I 10/60] + 1800 Exp[2 Pi I 11/60] + -1800 Exp[2 Pi I 13/60] + 740 Exp[2 Pi I 14/60] + -1800 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|"e" -> (-1600 Exp[2 Pi I/12] + 1600 Exp[2 Pi I 3/12]), "m" -> 9|>,
                <|
                  "e" -> (-36 + -248 Exp[2 Pi I/60] + 51 Exp[2 Pi I 2/60] + -102 Exp[2 Pi I 4/60] + 734 Exp[2 Pi I 5/60] + -102 Exp[2 Pi I 6/60] + 248 Exp[2 Pi I 7/60] + -51 Exp[2 Pi I 8/60] + 248 Exp[2 Pi I 9/60] + -138 Exp[2 Pi I 10/60] + 248 Exp[2 Pi I 11/60] + -248 Exp[2 Pi I 13/60] + 102 Exp[2 Pi I 14/60] + -248 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (411 + 536 Exp[2 Pi I/60] + 411 Exp[2 Pi I 2/60] + -411 Exp[2 Pi I 4/60] + -34 Exp[2 Pi I 5/60] + -411 Exp[2 Pi I 6/60] + -268 Exp[2 Pi I 7/60] + -411 Exp[2 Pi I 8/60] + -536 Exp[2 Pi I 9/60] + -288 Exp[2 Pi I 10/60] + -536 Exp[2 Pi I 11/60] + 268 Exp[2 Pi I 13/60] + 411 Exp[2 Pi I 14/60] + 502 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|"e" -> (2400 Exp[2 Pi I/12] + -2400 Exp[2 Pi I 3/12]), "m" -> -9|>,
                <|
                  "e" -> (1850 + -6560 Exp[2 Pi I/60] + 1850 Exp[2 Pi I 2/60] + -1850 Exp[2 Pi I 4/60] + 1660 Exp[2 Pi I 5/60] + -1850 Exp[2 Pi I 6/60] + 3280 Exp[2 Pi I 7/60] + -1850 Exp[2 Pi I 8/60] + 6560 Exp[2 Pi I 9/60] + -9260 Exp[2 Pi I 10/60] + 6560 Exp[2 Pi I 11/60] + -3280 Exp[2 Pi I 13/60] + 1850 Exp[2 Pi I 14/60] + -4900 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-1920 + 18720 Exp[2 Pi I 5/60] + 5760 Exp[2 Pi I 7/60] + 960 Exp[2 Pi I 10/60] + -5760 Exp[2 Pi I 13/60] + -18720 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-3105 + -7240 Exp[2 Pi I/60] + -3105 Exp[2 Pi I 2/60] + 3105 Exp[2 Pi I 4/60] + 31990 Exp[2 Pi I 5/60] + 3105 Exp[2 Pi I 6/60] + 3620 Exp[2 Pi I 7/60] + 3105 Exp[2 Pi I 8/60] + 7240 Exp[2 Pi I 9/60] + 2880 Exp[2 Pi I 10/60] + 7240 Exp[2 Pi I 11/60] + -3620 Exp[2 Pi I 13/60] + -3105 Exp[2 Pi I 14/60] + 24750 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-28800 + 1792 Exp[2 Pi I 2/60] + 1792 Exp[2 Pi I 4/60] + -63744 Exp[2 Pi I 5/60] + 1792 Exp[2 Pi I 6/60] + -29568 Exp[2 Pi I 7/60] + -1792 Exp[2 Pi I 8/60] + 13504 Exp[2 Pi I 10/60] + 29568 Exp[2 Pi I 13/60] + -1792 Exp[2 Pi I 14/60] + 63744 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (25080 + 119040 Exp[2 Pi I/60] + 25080 Exp[2 Pi I 2/60] + -25080 Exp[2 Pi I 4/60] + -73200 Exp[2 Pi I 5/60] + -25080 Exp[2 Pi I 6/60] + -59520 Exp[2 Pi I 7/60] + -25080 Exp[2 Pi I 8/60] + -119040 Exp[2 Pi I 9/60] + 109680 Exp[2 Pi I 10/60] + -119040 Exp[2 Pi I 11/60] + 59520 Exp[2 Pi I 13/60] + 25080 Exp[2 Pi I 14/60] + 45840 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-28800 + 6400 Exp[2 Pi I 2/60] + 6400 Exp[2 Pi I 4/60] + 76800 Exp[2 Pi I 5/60] + 6400 Exp[2 Pi I 6/60] + 67200 Exp[2 Pi I 7/60] + -6400 Exp[2 Pi I 8/60] + 11200 Exp[2 Pi I 10/60] + -67200 Exp[2 Pi I 13/60] + -6400 Exp[2 Pi I 14/60] + -76800 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (390 + 108080 Exp[2 Pi I/60] + 390 Exp[2 Pi I 2/60] + -390 Exp[2 Pi I 4/60] + -68900 Exp[2 Pi I 5/60] + -390 Exp[2 Pi I 6/60] + -54040 Exp[2 Pi I 7/60] + -390 Exp[2 Pi I 8/60] + -108080 Exp[2 Pi I 9/60] + 200640 Exp[2 Pi I 10/60] + -108080 Exp[2 Pi I 11/60] + 54040 Exp[2 Pi I 13/60] + 390 Exp[2 Pi I 14/60] + 39180 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (39040 + -28160 Exp[2 Pi I 2/60] + -28160 Exp[2 Pi I 4/60] + -64320 Exp[2 Pi I 5/60] + -28160 Exp[2 Pi I 6/60] + -94080 Exp[2 Pi I 7/60] + 28160 Exp[2 Pi I 8/60] + -5440 Exp[2 Pi I 10/60] + 94080 Exp[2 Pi I 13/60] + 28160 Exp[2 Pi I 14/60] + 64320 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (58652 + 96448 Exp[2 Pi I/60] + 58652 Exp[2 Pi I 2/60] + -58652 Exp[2 Pi I 4/60] + -201432 Exp[2 Pi I 5/60] + -58652 Exp[2 Pi I 6/60] + -48224 Exp[2 Pi I 7/60] + -58652 Exp[2 Pi I 8/60] + -96448 Exp[2 Pi I 9/60] + -41096 Exp[2 Pi I 10/60] + -96448 Exp[2 Pi I 11/60] + 48224 Exp[2 Pi I 13/60] + 58652 Exp[2 Pi I 14/60] + -104984 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-39040 + 28160 Exp[2 Pi I 2/60] + 28160 Exp[2 Pi I 4/60] + 64320 Exp[2 Pi I 5/60] + 28160 Exp[2 Pi I 6/60] + 94080 Exp[2 Pi I 7/60] + -28160 Exp[2 Pi I 8/60] + 5440 Exp[2 Pi I 10/60] + -94080 Exp[2 Pi I 13/60] + -28160 Exp[2 Pi I 14/60] + -64320 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (27270 + 117040 Exp[2 Pi I/60] + 27270 Exp[2 Pi I 2/60] + -27270 Exp[2 Pi I 4/60] + -15940 Exp[2 Pi I 5/60] + -27270 Exp[2 Pi I 6/60] + -58520 Exp[2 Pi I 7/60] + -27270 Exp[2 Pi I 8/60] + -117040 Exp[2 Pi I 9/60] + -144000 Exp[2 Pi I 10/60] + -117040 Exp[2 Pi I 11/60] + 58520 Exp[2 Pi I 13/60] + 27270 Exp[2 Pi I 14/60] + 101100 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (28800 + -6400 Exp[2 Pi I 2/60] + -6400 Exp[2 Pi I 4/60] + -76800 Exp[2 Pi I 5/60] + -6400 Exp[2 Pi I 6/60] + -67200 Exp[2 Pi I 7/60] + 6400 Exp[2 Pi I 8/60] + -11200 Exp[2 Pi I 10/60] + 67200 Exp[2 Pi I 13/60] + 6400 Exp[2 Pi I 14/60] + 76800 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (36600 + 115200 Exp[2 Pi I/60] + 36600 Exp[2 Pi I 2/60] + -36600 Exp[2 Pi I 4/60] + -102000 Exp[2 Pi I 5/60] + -36600 Exp[2 Pi I 6/60] + -57600 Exp[2 Pi I 7/60] + -36600 Exp[2 Pi I 8/60] + -115200 Exp[2 Pi I 9/60] + -74640 Exp[2 Pi I 10/60] + -115200 Exp[2 Pi I 11/60] + 57600 Exp[2 Pi I 13/60] + 36600 Exp[2 Pi I 14/60] + 13200 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (28800 + -1792 Exp[2 Pi I 2/60] + -1792 Exp[2 Pi I 4/60] + 63744 Exp[2 Pi I 5/60] + -1792 Exp[2 Pi I 6/60] + 29568 Exp[2 Pi I 7/60] + 1792 Exp[2 Pi I 8/60] + -13504 Exp[2 Pi I 10/60] + -29568 Exp[2 Pi I 13/60] + 1792 Exp[2 Pi I 14/60] + -63744 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-10785 + -9800 Exp[2 Pi I/60] + -10785 Exp[2 Pi I 2/60] + 10785 Exp[2 Pi I 4/60] + 31430 Exp[2 Pi I 5/60] + 10785 Exp[2 Pi I 6/60] + 4900 Exp[2 Pi I 7/60] + 10785 Exp[2 Pi I 8/60] + 9800 Exp[2 Pi I 9/60] + 13920 Exp[2 Pi I 10/60] + 9800 Exp[2 Pi I 11/60] + -4900 Exp[2 Pi I 13/60] + -10785 Exp[2 Pi I 14/60] + 21630 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (1920 + -18720 Exp[2 Pi I 5/60] + -5760 Exp[2 Pi I 7/60] + -960 Exp[2 Pi I 10/60] + 5760 Exp[2 Pi I 13/60] + 18720 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-3910 + -4640 Exp[2 Pi I/60] + -3910 Exp[2 Pi I 2/60] + 3910 Exp[2 Pi I 4/60] + 3260 Exp[2 Pi I 5/60] + 3910 Exp[2 Pi I 6/60] + 2320 Exp[2 Pi I 7/60] + 3910 Exp[2 Pi I 8/60] + 4640 Exp[2 Pi I 9/60] + 6100 Exp[2 Pi I 10/60] + 4640 Exp[2 Pi I 11/60] + -2320 Exp[2 Pi I 13/60] + -3910 Exp[2 Pi I 14/60] + -1380 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|"e" -> (-2400 Exp[2 Pi I/12] + 2400 Exp[2 Pi I 3/12]), "m" -> 9|>,
                <|
                  "e" -> (-357 + 280 Exp[2 Pi I/60] + -357 Exp[2 Pi I 2/60] + 357 Exp[2 Pi I 4/60] + -50 Exp[2 Pi I 5/60] + 357 Exp[2 Pi I 6/60] + -140 Exp[2 Pi I 7/60] + 357 Exp[2 Pi I 8/60] + -280 Exp[2 Pi I 9/60] + 576 Exp[2 Pi I 10/60] + -280 Exp[2 Pi I 11/60] + 140 Exp[2 Pi I 13/60] + -357 Exp[2 Pi I 14/60] + 230 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 719 Exp[2 Pi I/4], "m" -> -10|>,
                <|
                  "e" -> (165220 + -86640 Exp[2 Pi I/60] + 32320 Exp[2 Pi I 2/60] + -113120 Exp[2 Pi I 4/60] + -71640 Exp[2 Pi I 5/60] + -113120 Exp[2 Pi I 6/60] + 115520 Exp[2 Pi I 7/60] + -32320 Exp[2 Pi I 8/60] + 86640 Exp[2 Pi I 9/60] + 20840 Exp[2 Pi I 10/60] + 86640 Exp[2 Pi I 11/60] + -115520 Exp[2 Pi I 13/60] + 113120 Exp[2 Pi I 14/60] + -68730 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (-3240 + 4988 Exp[2 Pi I/60] + -16640 Exp[2 Pi I 2/60] + 8320 Exp[2 Pi I 4/60] + 8320 Exp[2 Pi I 6/60] + 16640 Exp[2 Pi I 8/60] + -4988 Exp[2 Pi I 9/60] + -10160 Exp[2 Pi I 10/60] + -4988 Exp[2 Pi I 11/60] + -8320 Exp[2 Pi I 14/60] + 18224 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (632124 + 236232 Exp[2 Pi I/60] + -579360 Exp[2 Pi I 2/60] + -153168 Exp[2 Pi I 4/60] + -331560 Exp[2 Pi I 5/60] + -153168 Exp[2 Pi I 6/60] + 529440 Exp[2 Pi I 7/60] + 579360 Exp[2 Pi I 8/60] + -236232 Exp[2 Pi I 9/60] + -362040 Exp[2 Pi I 10/60] + -236232 Exp[2 Pi I 11/60] + -529440 Exp[2 Pi I 13/60] + 153168 Exp[2 Pi I 14/60] + 718086 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-13840 + 62920 Exp[2 Pi I/60] + -73920 Exp[2 Pi I 2/60] + 36960 Exp[2 Pi I 4/60] + 36960 Exp[2 Pi I 6/60] + 73920 Exp[2 Pi I 8/60] + -62920 Exp[2 Pi I 9/60] + -46240 Exp[2 Pi I 10/60] + -62920 Exp[2 Pi I 11/60] + -36960 Exp[2 Pi I 14/60] + 110325 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (1310584 + -2289016 Exp[2 Pi I/60] + 2463840 Exp[2 Pi I 2/60] + -1806064 Exp[2 Pi I 4/60] + -368800 Exp[2 Pi I 5/60] + -1806064 Exp[2 Pi I 6/60] + 566880 Exp[2 Pi I 7/60] + -2463840 Exp[2 Pi I 8/60] + 2289016 Exp[2 Pi I 9/60] + 1527040 Exp[2 Pi I 10/60] + 2289016 Exp[2 Pi I 11/60] + -566880 Exp[2 Pi I 13/60] + 1806064 Exp[2 Pi I 14/60] + -3450160 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (524880 + -2188536 Exp[2 Pi I/60] + 2695680 Exp[2 Pi I 2/60] + -1347840 Exp[2 Pi I 4/60] + -1347840 Exp[2 Pi I 6/60] + -2695680 Exp[2 Pi I 8/60] + 2188536 Exp[2 Pi I 9/60] + 1645920 Exp[2 Pi I 10/60] + 2188536 Exp[2 Pi I 11/60] + 1347840 Exp[2 Pi I 14/60] + -3642528 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-263080 + 3034360 Exp[2 Pi I/60] + -3706080 Exp[2 Pi I 2/60] + 1658480 Exp[2 Pi I 4/60] + -158560 Exp[2 Pi I 5/60] + 1658480 Exp[2 Pi I 6/60] + 211680 Exp[2 Pi I 7/60] + 3706080 Exp[2 Pi I 8/60] + -3034360 Exp[2 Pi I 9/60] + -2292160 Exp[2 Pi I 10/60] + -3034360 Exp[2 Pi I 11/60] + -211680 Exp[2 Pi I 13/60] + -1658480 Exp[2 Pi I 14/60] + 5193440 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (1813040 + -8242520 Exp[2 Pi I/60] + 9683520 Exp[2 Pi I 2/60] + -4841760 Exp[2 Pi I 4/60] + -4841760 Exp[2 Pi I 6/60] + -9683520 Exp[2 Pi I 8/60] + 8242520 Exp[2 Pi I 9/60] + 6057440 Exp[2 Pi I 10/60] + 8242520 Exp[2 Pi I 11/60] + 4841760 Exp[2 Pi I 14/60] + -13535850 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (156352 + -1636056 Exp[2 Pi I/60] + 1789280 Exp[2 Pi I 2/60] + -860944 Exp[2 Pi I 4/60] + -49680 Exp[2 Pi I 5/60] + -860944 Exp[2 Pi I 6/60] + 58720 Exp[2 Pi I 7/60] + -1789280 Exp[2 Pi I 8/60] + 1636056 Exp[2 Pi I 9/60] + 1106320 Exp[2 Pi I 10/60] + 1636056 Exp[2 Pi I 11/60] + -58720 Exp[2 Pi I 13/60] + 860944 Exp[2 Pi I 14/60] + -2275508 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (526608 + -1577336 Exp[2 Pi I/60] + 1789280 Exp[2 Pi I 2/60] + -928336 Exp[2 Pi I 4/60] + 49680 Exp[2 Pi I 5/60] + -928336 Exp[2 Pi I 6/60] + -58720 Exp[2 Pi I 7/60] + -1789280 Exp[2 Pi I 8/60] + 1577336 Exp[2 Pi I 9/60] + 1106320 Exp[2 Pi I 10/60] + 1577336 Exp[2 Pi I 11/60] + 58720 Exp[2 Pi I 13/60] + 928336 Exp[2 Pi I 14/60] + -2266468 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-1813040 + 8242520 Exp[2 Pi I/60] + -9683520 Exp[2 Pi I 2/60] + 4841760 Exp[2 Pi I 4/60] + 4841760 Exp[2 Pi I 6/60] + 9683520 Exp[2 Pi I 8/60] + -8242520 Exp[2 Pi I 9/60] + -6057440 Exp[2 Pi I 10/60] + -8242520 Exp[2 Pi I 11/60] + -4841760 Exp[2 Pi I 14/60] + 13535850 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-1150840 + 3246040 Exp[2 Pi I/60] + -3706080 Exp[2 Pi I 2/60] + 2047600 Exp[2 Pi I 4/60] + 158560 Exp[2 Pi I 5/60] + 2047600 Exp[2 Pi I 6/60] + -211680 Exp[2 Pi I 7/60] + 3706080 Exp[2 Pi I 8/60] + -3246040 Exp[2 Pi I 9/60] + -2292160 Exp[2 Pi I 10/60] + -3246040 Exp[2 Pi I 11/60] + 211680 Exp[2 Pi I 13/60] + -2047600 Exp[2 Pi I 14/60] + 5246560 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-524880 + 2188536 Exp[2 Pi I/60] + -2695680 Exp[2 Pi I 2/60] + 1347840 Exp[2 Pi I 4/60] + 1347840 Exp[2 Pi I 6/60] + 2695680 Exp[2 Pi I 8/60] + -2188536 Exp[2 Pi I 9/60] + -1645920 Exp[2 Pi I 10/60] + -2188536 Exp[2 Pi I 11/60] + -1347840 Exp[2 Pi I 14/60] + 3642528 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-373784 + -1722136 Exp[2 Pi I/60] + 2463840 Exp[2 Pi I 2/60] + -657776 Exp[2 Pi I 4/60] + 368800 Exp[2 Pi I 5/60] + -657776 Exp[2 Pi I 6/60] + -566880 Exp[2 Pi I 7/60] + -2463840 Exp[2 Pi I 8/60] + 1722136 Exp[2 Pi I 9/60] + 1527040 Exp[2 Pi I 10/60] + 1722136 Exp[2 Pi I 11/60] + 566880 Exp[2 Pi I 13/60] + 657776 Exp[2 Pi I 14/60] + -3252080 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (13840 + -62920 Exp[2 Pi I/60] + 73920 Exp[2 Pi I 2/60] + -36960 Exp[2 Pi I 4/60] + -36960 Exp[2 Pi I 6/60] + -73920 Exp[2 Pi I 8/60] + 62920 Exp[2 Pi I 9/60] + 46240 Exp[2 Pi I 10/60] + 62920 Exp[2 Pi I 11/60] + 36960 Exp[2 Pi I 14/60] + -110325 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-849444 + 765672 Exp[2 Pi I/60] + -579360 Exp[2 Pi I 2/60] + 732528 Exp[2 Pi I 4/60] + 331560 Exp[2 Pi I 5/60] + 732528 Exp[2 Pi I 6/60] + -529440 Exp[2 Pi I 7/60] + 579360 Exp[2 Pi I 8/60] + -765672 Exp[2 Pi I 9/60] + -362040 Exp[2 Pi I 10/60] + -765672 Exp[2 Pi I 11/60] + 529440 Exp[2 Pi I 13/60] + -732528 Exp[2 Pi I 14/60] + 915966 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (3240 + -4988 Exp[2 Pi I/60] + 16640 Exp[2 Pi I 2/60] + -8320 Exp[2 Pi I 4/60] + -8320 Exp[2 Pi I 6/60] + -16640 Exp[2 Pi I 8/60] + 4988 Exp[2 Pi I 9/60] + 10160 Exp[2 Pi I 10/60] + 4988 Exp[2 Pi I 11/60] + 8320 Exp[2 Pi I 14/60] + -18224 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-153740 + 28880 Exp[2 Pi I/60] + 32320 Exp[2 Pi I 2/60] + 80800 Exp[2 Pi I 4/60] + 71640 Exp[2 Pi I 5/60] + 80800 Exp[2 Pi I 6/60] + -115520 Exp[2 Pi I 7/60] + -32320 Exp[2 Pi I 8/60] + -28880 Exp[2 Pi I 9/60] + 20840 Exp[2 Pi I 10/60] + -28880 Exp[2 Pi I 11/60] + 115520 Exp[2 Pi I 13/60] + -80800 Exp[2 Pi I 14/60] + -24850 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|"e" -> -719 Exp[2 Pi I/4], "m" -> 10|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (576 + -140 Exp[2 Pi I/60] + 357 Exp[2 Pi I 2/60] + -50 Exp[2 Pi I 5/60] + -140 Exp[2 Pi I 7/60] + -357 Exp[2 Pi I 8/60] + 140 Exp[2 Pi I 9/60] + -576 Exp[2 Pi I 10/60] + 140 Exp[2 Pi I 11/60] + 140 Exp[2 Pi I 13/60] + -40 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|"e" -> 2400 Exp[2 Pi I/12], "m" -> -9|>,
                <|
                  "e" -> (6100 + 2320 Exp[2 Pi I/60] + 3910 Exp[2 Pi I 2/60] + 3260 Exp[2 Pi I 5/60] + 2320 Exp[2 Pi I 7/60] + -3910 Exp[2 Pi I 8/60] + -2320 Exp[2 Pi I 9/60] + -6100 Exp[2 Pi I 10/60] + -2320 Exp[2 Pi I 11/60] + -2320 Exp[2 Pi I 13/60] + -4200 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-960 + -5760 Exp[2 Pi I/60] + 18720 Exp[2 Pi I 5/60] + 5760 Exp[2 Pi I 7/60] + 5760 Exp[2 Pi I 9/60] + -960 Exp[2 Pi I 10/60] + 5760 Exp[2 Pi I 11/60] + -5760 Exp[2 Pi I 13/60] + -5760 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (13920 + 4900 Exp[2 Pi I/60] + 10785 Exp[2 Pi I 2/60] + 31430 Exp[2 Pi I 5/60] + 4900 Exp[2 Pi I 7/60] + -10785 Exp[2 Pi I 8/60] + -4900 Exp[2 Pi I 9/60] + -13920 Exp[2 Pi I 10/60] + -4900 Exp[2 Pi I 11/60] + -4900 Exp[2 Pi I 13/60] + -57960 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-17088 + 29568 Exp[2 Pi I/60] + -1792 Exp[2 Pi I 2/60] + 3584 Exp[2 Pi I 4/60] + -63744 Exp[2 Pi I 5/60] + 3584 Exp[2 Pi I 6/60] + -29568 Exp[2 Pi I 7/60] + 1792 Exp[2 Pi I 8/60] + -29568 Exp[2 Pi I 9/60] + -13504 Exp[2 Pi I 10/60] + -29568 Exp[2 Pi I 11/60] + 29568 Exp[2 Pi I 13/60] + -3584 Exp[2 Pi I 14/60] + 29568 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-74640 + -57600 Exp[2 Pi I/60] + -36600 Exp[2 Pi I 2/60] + -102000 Exp[2 Pi I 5/60] + -57600 Exp[2 Pi I 7/60] + 36600 Exp[2 Pi I 8/60] + 57600 Exp[2 Pi I 9/60] + 74640 Exp[2 Pi I 10/60] + 57600 Exp[2 Pi I 11/60] + 57600 Exp[2 Pi I 13/60] + 146400 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-24000 + -67200 Exp[2 Pi I/60] + -6400 Exp[2 Pi I 2/60] + 12800 Exp[2 Pi I 4/60] + 76800 Exp[2 Pi I 5/60] + 12800 Exp[2 Pi I 6/60] + 67200 Exp[2 Pi I 7/60] + 6400 Exp[2 Pi I 8/60] + 67200 Exp[2 Pi I 9/60] + -11200 Exp[2 Pi I 10/60] + 67200 Exp[2 Pi I 11/60] + -67200 Exp[2 Pi I 13/60] + -12800 Exp[2 Pi I 14/60] + -67200 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (-144000 + -58520 Exp[2 Pi I/60] + -27270 Exp[2 Pi I 2/60] + -15940 Exp[2 Pi I 5/60] + -58520 Exp[2 Pi I 7/60] + 27270 Exp[2 Pi I 8/60] + 58520 Exp[2 Pi I 9/60] + 144000 Exp[2 Pi I 10/60] + 58520 Exp[2 Pi I 11/60] + 58520 Exp[2 Pi I 13/60] + -26640 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (61760 + 94080 Exp[2 Pi I/60] + 28160 Exp[2 Pi I 2/60] + -56320 Exp[2 Pi I 4/60] + -64320 Exp[2 Pi I 5/60] + -56320 Exp[2 Pi I 6/60] + -94080 Exp[2 Pi I 7/60] + -28160 Exp[2 Pi I 8/60] + -94080 Exp[2 Pi I 9/60] + 5440 Exp[2 Pi I 10/60] + -94080 Exp[2 Pi I 11/60] + 94080 Exp[2 Pi I 13/60] + 56320 Exp[2 Pi I 14/60] + 94080 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-41096 + -48224 Exp[2 Pi I/60] + -58652 Exp[2 Pi I 2/60] + -201432 Exp[2 Pi I 5/60] + -48224 Exp[2 Pi I 7/60] + 58652 Exp[2 Pi I 8/60] + 48224 Exp[2 Pi I 9/60] + 41096 Exp[2 Pi I 10/60] + 48224 Exp[2 Pi I 11/60] + 48224 Exp[2 Pi I 13/60] + 354640 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (-61760 + -94080 Exp[2 Pi I/60] + -28160 Exp[2 Pi I 2/60] + 56320 Exp[2 Pi I 4/60] + 64320 Exp[2 Pi I 5/60] + 56320 Exp[2 Pi I 6/60] + 94080 Exp[2 Pi I 7/60] + 28160 Exp[2 Pi I 8/60] + 94080 Exp[2 Pi I 9/60] + -5440 Exp[2 Pi I 10/60] + 94080 Exp[2 Pi I 11/60] + -94080 Exp[2 Pi I 13/60] + -56320 Exp[2 Pi I 14/60] + -94080 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (200640 + -54040 Exp[2 Pi I/60] + -390 Exp[2 Pi I 2/60] + -68900 Exp[2 Pi I 5/60] + -54040 Exp[2 Pi I 7/60] + 390 Exp[2 Pi I 8/60] + 54040 Exp[2 Pi I 9/60] + -200640 Exp[2 Pi I 10/60] + 54040 Exp[2 Pi I 11/60] + 54040 Exp[2 Pi I 13/60] + 83760 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (24000 + 67200 Exp[2 Pi I/60] + 6400 Exp[2 Pi I 2/60] + -12800 Exp[2 Pi I 4/60] + -76800 Exp[2 Pi I 5/60] + -12800 Exp[2 Pi I 6/60] + -67200 Exp[2 Pi I 7/60] + -6400 Exp[2 Pi I 8/60] + -67200 Exp[2 Pi I 9/60] + 11200 Exp[2 Pi I 10/60] + -67200 Exp[2 Pi I 11/60] + 67200 Exp[2 Pi I 13/60] + 12800 Exp[2 Pi I 14/60] + 67200 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (109680 + -59520 Exp[2 Pi I/60] + -25080 Exp[2 Pi I 2/60] + -73200 Exp[2 Pi I 5/60] + -59520 Exp[2 Pi I 7/60] + 25080 Exp[2 Pi I 8/60] + 59520 Exp[2 Pi I 9/60] + -109680 Exp[2 Pi I 10/60] + 59520 Exp[2 Pi I 11/60] + 59520 Exp[2 Pi I 13/60] + 86880 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (17088 + -29568 Exp[2 Pi I/60] + 1792 Exp[2 Pi I 2/60] + -3584 Exp[2 Pi I 4/60] + 63744 Exp[2 Pi I 5/60] + -3584 Exp[2 Pi I 6/60] + 29568 Exp[2 Pi I 7/60] + -1792 Exp[2 Pi I 8/60] + 29568 Exp[2 Pi I 9/60] + 13504 Exp[2 Pi I 10/60] + 29568 Exp[2 Pi I 11/60] + -29568 Exp[2 Pi I 13/60] + 3584 Exp[2 Pi I 14/60] + -29568 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (2880 + 3620 Exp[2 Pi I/60] + 3105 Exp[2 Pi I 2/60] + 31990 Exp[2 Pi I 5/60] + 3620 Exp[2 Pi I 7/60] + -3105 Exp[2 Pi I 8/60] + -3620 Exp[2 Pi I 9/60] + -2880 Exp[2 Pi I 10/60] + -3620 Exp[2 Pi I 11/60] + -3620 Exp[2 Pi I 13/60] + -60360 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (960 + 5760 Exp[2 Pi I/60] + -18720 Exp[2 Pi I 5/60] + -5760 Exp[2 Pi I 7/60] + -5760 Exp[2 Pi I 9/60] + 960 Exp[2 Pi I 10/60] + -5760 Exp[2 Pi I 11/60] + 5760 Exp[2 Pi I 13/60] + 5760 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-9260 + 3280 Exp[2 Pi I/60] + -1850 Exp[2 Pi I 2/60] + 1660 Exp[2 Pi I 5/60] + 3280 Exp[2 Pi I 7/60] + 1850 Exp[2 Pi I 8/60] + -3280 Exp[2 Pi I 9/60] + 9260 Exp[2 Pi I 10/60] + -3280 Exp[2 Pi I 11/60] + -3280 Exp[2 Pi I 13/60] + -40 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|"e" -> -2400 Exp[2 Pi I/12], "m" -> 9|>,
                <|
                  "e" -> (-288 + -268 Exp[2 Pi I/60] + -411 Exp[2 Pi I 2/60] + -34 Exp[2 Pi I 5/60] + -268 Exp[2 Pi I 7/60] + 411 Exp[2 Pi I 8/60] + 268 Exp[2 Pi I 9/60] + 288 Exp[2 Pi I 10/60] + 268 Exp[2 Pi I 11/60] + 268 Exp[2 Pi I 13/60] + -200 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-225 + -51 Exp[2 Pi I 2/60] + -51 Exp[2 Pi I 4/60] + 734 Exp[2 Pi I 5/60] + -51 Exp[2 Pi I 6/60] + 248 Exp[2 Pi I 7/60] + 51 Exp[2 Pi I 8/60] + 138 Exp[2 Pi I 10/60] + -248 Exp[2 Pi I 13/60] + 51 Exp[2 Pi I 14/60] + -734 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|"e" -> 1600 Exp[2 Pi I/12], "m" -> -9|>,
                <|
                  "e" -> (-3470 + -370 Exp[2 Pi I 2/60] + -370 Exp[2 Pi I 4/60] + 7180 Exp[2 Pi I 5/60] + -370 Exp[2 Pi I 6/60] + 1800 Exp[2 Pi I 7/60] + 370 Exp[2 Pi I 8/60] + 1920 Exp[2 Pi I 10/60] + -1800 Exp[2 Pi I 13/60] + 370 Exp[2 Pi I 14/60] + -7180 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (7680 + -3840 Exp[2 Pi I/60] + 1920 Exp[2 Pi I 5/60] + 3840 Exp[2 Pi I 7/60] + 3840 Exp[2 Pi I 9/60] + -4800 Exp[2 Pi I 10/60] + 3840 Exp[2 Pi I 11/60] + -3840 Exp[2 Pi I 13/60] + 6720 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (14035 + -5015 Exp[2 Pi I 2/60] + -5015 Exp[2 Pi I 4/60] + -25610 Exp[2 Pi I 5/60] + -5015 Exp[2 Pi I 6/60] + -32680 Exp[2 Pi I 7/60] + 5015 Exp[2 Pi I 8/60] + -4510 Exp[2 Pi I 10/60] + 32680 Exp[2 Pi I 13/60] + 5015 Exp[2 Pi I 14/60] + 25610 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-116992 + 19712 Exp[2 Pi I/60] + -8960 Exp[2 Pi I 2/60] + -5376 Exp[2 Pi I 4/60] + -32640 Exp[2 Pi I 5/60] + -5376 Exp[2 Pi I 6/60] + 8960 Exp[2 Pi I 8/60] + -19712 Exp[2 Pi I 9/60] + 47680 Exp[2 Pi I 10/60] + -19712 Exp[2 Pi I 11/60] + 5376 Exp[2 Pi I 14/60] + 9856 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (76440 + -7320 Exp[2 Pi I 2/60] + -7320 Exp[2 Pi I 4/60] + -91440 Exp[2 Pi I 5/60] + -7320 Exp[2 Pi I 6/60] + -65760 Exp[2 Pi I 7/60] + 7320 Exp[2 Pi I 8/60] + -34560 Exp[2 Pi I 10/60] + 65760 Exp[2 Pi I 13/60] + 7320 Exp[2 Pi I 14/60] + 91440 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (108800 + -44800 Exp[2 Pi I/60] + 19200 Exp[2 Pi I 2/60] + 32000 Exp[2 Pi I 4/60] + 22400 Exp[2 Pi I 5/60] + 32000 Exp[2 Pi I 6/60] + 44800 Exp[2 Pi I 7/60] + -19200 Exp[2 Pi I 8/60] + 44800 Exp[2 Pi I 9/60] + -81600 Exp[2 Pi I 10/60] + 44800 Exp[2 Pi I 11/60] + -44800 Exp[2 Pi I 13/60] + -32000 Exp[2 Pi I 14/60] + -16000 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (77390 + 27850 Exp[2 Pi I 2/60] + 27850 Exp[2 Pi I 4/60] + 184540 Exp[2 Pi I 5/60] + 27850 Exp[2 Pi I 6/60] + 113840 Exp[2 Pi I 7/60] + -27850 Exp[2 Pi I 8/60] + -52620 Exp[2 Pi I 10/60] + -113840 Exp[2 Pi I 13/60] + -27850 Exp[2 Pi I 14/60] + -184540 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (184320 + 62720 Exp[2 Pi I/60] + 140800 Exp[2 Pi I 2/60] + 84480 Exp[2 Pi I 4/60] + -11520 Exp[2 Pi I 5/60] + 84480 Exp[2 Pi I 6/60] + -140800 Exp[2 Pi I 8/60] + -62720 Exp[2 Pi I 9/60] + -128960 Exp[2 Pi I 10/60] + -62720 Exp[2 Pi I 11/60] + -84480 Exp[2 Pi I 14/60] + 31360 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (126060 + 3476 Exp[2 Pi I 2/60] + 3476 Exp[2 Pi I 4/60] + 131208 Exp[2 Pi I 5/60] + 3476 Exp[2 Pi I 6/60] + -186384 Exp[2 Pi I 7/60] + -3476 Exp[2 Pi I 8/60] + -64768 Exp[2 Pi I 10/60] + 186384 Exp[2 Pi I 13/60] + -3476 Exp[2 Pi I 14/60] + -131208 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (128000 + -62720 Exp[2 Pi I/60] + 84480 Exp[2 Pi I 2/60] + 140800 Exp[2 Pi I 4/60] + 31360 Exp[2 Pi I 5/60] + 140800 Exp[2 Pi I 6/60] + 62720 Exp[2 Pi I 7/60] + -84480 Exp[2 Pi I 8/60] + 62720 Exp[2 Pi I 9/60] + -139840 Exp[2 Pi I 10/60] + 62720 Exp[2 Pi I 11/60] + -62720 Exp[2 Pi I 13/60] + -140800 Exp[2 Pi I 14/60] + -51200 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-143410 + 18890 Exp[2 Pi I 2/60] + 18890 Exp[2 Pi I 4/60] + 237500 Exp[2 Pi I 5/60] + 18890 Exp[2 Pi I 6/60] + 109360 Exp[2 Pi I 7/60] + -18890 Exp[2 Pi I 8/60] + 62260 Exp[2 Pi I 10/60] + -109360 Exp[2 Pi I 13/60] + -18890 Exp[2 Pi I 14/60] + -237500 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (121600 + 44800 Exp[2 Pi I/60] + 32000 Exp[2 Pi I 2/60] + 19200 Exp[2 Pi I 4/60] + -28800 Exp[2 Pi I 5/60] + 19200 Exp[2 Pi I 6/60] + -32000 Exp[2 Pi I 8/60] + -44800 Exp[2 Pi I 9/60] + -59200 Exp[2 Pi I 10/60] + -44800 Exp[2 Pi I 11/60] + -19200 Exp[2 Pi I 14/60] + 22400 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-42600 + -11160 Exp[2 Pi I 2/60] + -11160 Exp[2 Pi I 4/60] + -120240 Exp[2 Pi I 5/60] + -11160 Exp[2 Pi I 6/60] + -63840 Exp[2 Pi I 7/60] + 11160 Exp[2 Pi I 8/60] + 26880 Exp[2 Pi I 10/60] + 63840 Exp[2 Pi I 13/60] + 11160 Exp[2 Pi I 14/60] + 120240 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-113408 + -19712 Exp[2 Pi I/60] + -5376 Exp[2 Pi I 2/60] + -8960 Exp[2 Pi I 4/60] + 9856 Exp[2 Pi I 5/60] + -8960 Exp[2 Pi I 6/60] + 19712 Exp[2 Pi I 7/60] + 5376 Exp[2 Pi I 8/60] + 19712 Exp[2 Pi I 9/60] + 74688 Exp[2 Pi I 10/60] + 19712 Exp[2 Pi I 11/60] + -19712 Exp[2 Pi I 13/60] + 8960 Exp[2 Pi I 14/60] + 12928 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (18835 + -2455 Exp[2 Pi I 2/60] + -2455 Exp[2 Pi I 4/60] + -26170 Exp[2 Pi I 5/60] + -2455 Exp[2 Pi I 6/60] + -31400 Exp[2 Pi I 7/60] + 2455 Exp[2 Pi I 8/60] + -8190 Exp[2 Pi I 10/60] + 31400 Exp[2 Pi I 13/60] + 2455 Exp[2 Pi I 14/60] + 26170 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (7680 + 3840 Exp[2 Pi I/60] + -10560 Exp[2 Pi I 5/60] + -3840 Exp[2 Pi I 9/60] + -2880 Exp[2 Pi I 10/60] + -3840 Exp[2 Pi I 11/60] + 1920 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (4850 + 1550 Exp[2 Pi I 2/60] + 1550 Exp[2 Pi I 4/60] + 8780 Exp[2 Pi I 5/60] + 1550 Exp[2 Pi I 6/60] + 840 Exp[2 Pi I 7/60] + -1550 Exp[2 Pi I 8/60] + -3200 Exp[2 Pi I 10/60] + -840 Exp[2 Pi I 13/60] + -1550 Exp[2 Pi I 14/60] + -8780 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|"e" -> -1600 Exp[2 Pi I/4], "m" -> 9|>,
                <|
                  "e" -> (95 + 205 Exp[2 Pi I 2/60] + 205 Exp[2 Pi I 4/60] + 718 Exp[2 Pi I 5/60] + 205 Exp[2 Pi I 6/60] + 376 Exp[2 Pi I 7/60] + -205 Exp[2 Pi I 8/60] + -150 Exp[2 Pi I 10/60] + -376 Exp[2 Pi I 13/60] + -205 Exp[2 Pi I 14/60] + -718 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 5
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "H",
          "dim" -> 5,
          "from" -> <|"irrep" -> "Hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|
                  "e" -> (523672837136 + 270302421822 Exp[2 Pi I/60] + 204659012438 Exp[2 Pi I 2/60] + -409318024876 Exp[2 Pi I 4/60] + 243451604385 Exp[2 Pi I 5/60] + -409318024876 Exp[2 Pi I 6/60] + -270302421822 Exp[2 Pi I 7/60] + -204659012438 Exp[2 Pi I 8/60] + -270302421822 Exp[2 Pi I 9/60] + 114354812260 Exp[2 Pi I 10/60] + -270302421822 Exp[2 Pi I 11/60] + 270302421822 Exp[2 Pi I 13/60] + 409318024876 Exp[2 Pi I 14/60] + 270302421822 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (1030165243080 + 668948955040 Exp[2 Pi I/60] + 247668200600 Exp[2 Pi I 2/60] + -1388580608560 Exp[2 Pi I 4/60] + 746846793660 Exp[2 Pi I 5/60] + -1388580608560 Exp[2 Pi I 6/60] + -1364548688480 Exp[2 Pi I 7/60] + -247668200600 Exp[2 Pi I 8/60] + -668948955040 Exp[2 Pi I 9/60] + -772791812200 Exp[2 Pi I 10/60] + -668948955040 Exp[2 Pi I 11/60] + 1364548688480 Exp[2 Pi I 13/60] + 1388580608560 Exp[2 Pi I 14/60] + 421041592360 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (3416343130592 + -46582699008 Exp[2 Pi I/60] + 1296612666128 Exp[2 Pi I 2/60] + -2593225332256 Exp[2 Pi I 4/60] + 2450247487674 Exp[2 Pi I 5/60] + -2593225332256 Exp[2 Pi I 6/60] + 46582699008 Exp[2 Pi I 7/60] + -1296612666128 Exp[2 Pi I 8/60] + 46582699008 Exp[2 Pi I 9/60] + 823117798336 Exp[2 Pi I 10/60] + 46582699008 Exp[2 Pi I 11/60] + -46582699008 Exp[2 Pi I 13/60] + 2593225332256 Exp[2 Pi I 14/60] + -46582699008 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-9370278433656 + -13983149187168 Exp[2 Pi I/60] + -8862061330344 Exp[2 Pi I 2/60] + 11454910240848 Exp[2 Pi I 4/60] + -7344928723164 Exp[2 Pi I 5/60] + 11454910240848 Exp[2 Pi I 6/60] + 9155591566752 Exp[2 Pi I 7/60] + 8862061330344 Exp[2 Pi I 8/60] + 13983149187168 Exp[2 Pi I 9/60] + -498661849128 Exp[2 Pi I 10/60] + 13983149187168 Exp[2 Pi I 11/60] + -9155591566752 Exp[2 Pi I 13/60] + -11454910240848 Exp[2 Pi I 14/60] + -12889938642600 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-28725723617360 + -9048439815642 Exp[2 Pi I/60] + -11424005134510 Exp[2 Pi I 2/60] + 22848010269020 Exp[2 Pi I 4/60] + 14455314729261 Exp[2 Pi I 5/60] + 22848010269020 Exp[2 Pi I 6/60] + 9048439815642 Exp[2 Pi I 7/60] + 11424005134510 Exp[2 Pi I 8/60] + 9048439815642 Exp[2 Pi I 9/60] + -5877713348340 Exp[2 Pi I 10/60] + 9048439815642 Exp[2 Pi I 11/60] + -9048439815642 Exp[2 Pi I 13/60] + -22848010269020 Exp[2 Pi I 14/60] + -9048439815642 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (40457062998944 + -14961691721408 Exp[2 Pi I/60] + -6127470450080 Exp[2 Pi I 2/60] + -21801415497920 Exp[2 Pi I 4/60] + -16551815846352 Exp[2 Pi I 5/60] + -21801415497920 Exp[2 Pi I 6/60] + -2202943940288 Exp[2 Pi I 7/60] + 6127470450080 Exp[2 Pi I 8/60] + 14961691721408 Exp[2 Pi I 9/60] + -6927188902176 Exp[2 Pi I 10/60] + 14961691721408 Exp[2 Pi I 11/60] + 2202943940288 Exp[2 Pi I 13/60] + 21801415497920 Exp[2 Pi I 14/60] + -962704288544 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-75950500511424 + -17570754929664 Exp[2 Pi I/60] + -25433071456416 Exp[2 Pi I 2/60] + 50866142912832 Exp[2 Pi I 4/60] + 1408289678712 Exp[2 Pi I 5/60] + 50866142912832 Exp[2 Pi I 6/60] + 17570754929664 Exp[2 Pi I 7/60] + 25433071456416 Exp[2 Pi I 8/60] + 17570754929664 Exp[2 Pi I 9/60] + -25084357598592 Exp[2 Pi I 10/60] + 17570754929664 Exp[2 Pi I 11/60] + -17570754929664 Exp[2 Pi I 13/60] + -50866142912832 Exp[2 Pi I 14/60] + -17570754929664 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-49758271962080 + -77027838472640 Exp[2 Pi I/60] + -45227501120800 Exp[2 Pi I 2/60] + 43781327965760 Exp[2 Pi I 4/60] + -43037202071280 Exp[2 Pi I 5/60] + 43781327965760 Exp[2 Pi I 6/60] + 59687729727040 Exp[2 Pi I 7/60] + 45227501120800 Exp[2 Pi I 8/60] + 77027838472640 Exp[2 Pi I 9/60] + -27935140778400 Exp[2 Pi I 10/60] + 77027838472640 Exp[2 Pi I 11/60] + -59687729727040 Exp[2 Pi I 13/60] + -43781327965760 Exp[2 Pi I 14/60] + -60755825923040 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (75168028492960 + -16893143464548 Exp[2 Pi I/60] + 17219477472860 Exp[2 Pi I 2/60] + -34438954945720 Exp[2 Pi I 4/60] + -1039306814286 Exp[2 Pi I 5/60] + -34438954945720 Exp[2 Pi I 6/60] + 16893143464548 Exp[2 Pi I 7/60] + -17219477472860 Exp[2 Pi I 8/60] + 16893143464548 Exp[2 Pi I 9/60] + 40729073547240 Exp[2 Pi I 10/60] + 16893143464548 Exp[2 Pi I 11/60] + -16893143464548 Exp[2 Pi I 13/60] + 34438954945720 Exp[2 Pi I 14/60] + -16893143464548 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-11039546300432 + -34563054000384 Exp[2 Pi I/60] + 62526598111952 Exp[2 Pi I 2/60] + -23114404971424 Exp[2 Pi I 4/60] + -14337026737592 Exp[2 Pi I 5/60] + -23114404971424 Exp[2 Pi I 6/60] + 34721541593856 Exp[2 Pi I 7/60] + -62526598111952 Exp[2 Pi I 8/60] + 34563054000384 Exp[2 Pi I 9/60] + 21986627951184 Exp[2 Pi I 10/60] + 34563054000384 Exp[2 Pi I 11/60] + -34721541593856 Exp[2 Pi I 13/60] + 23114404971424 Exp[2 Pi I 14/60] + -14000817618320 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|"e" -> 247783929998748 Exp[2 Pi I/12], "m" -> 0|>,
                <|
                  "e" -> (45101032922608 + -34721541593856 Exp[2 Pi I/60] + -39412193140528 Exp[2 Pi I 2/60] + -23114404971424 Exp[2 Pi I 4/60] + 6225209644472 Exp[2 Pi I 5/60] + -23114404971424 Exp[2 Pi I 6/60] + 34563054000384 Exp[2 Pi I 7/60] + 39412193140528 Exp[2 Pi I 8/60] + 34721541593856 Exp[2 Pi I 9/60] + -34153951271856 Exp[2 Pi I 10/60] + 34721541593856 Exp[2 Pi I 11/60] + -34563054000384 Exp[2 Pi I 13/60] + 23114404971424 Exp[2 Pi I 14/60] + -55283777975920 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (238203656493920 + 116409881792412 Exp[2 Pi I/60] + 108562562345380 Exp[2 Pi I 2/60] + -217125124690760 Exp[2 Pi I 4/60] + 70640071936434 Exp[2 Pi I 5/60] + -217125124690760 Exp[2 Pi I 6/60] + -116409881792412 Exp[2 Pi I 7/60] + -108562562345380 Exp[2 Pi I 8/60] + -116409881792412 Exp[2 Pi I 9/60] + 21078531803160 Exp[2 Pi I 10/60] + -116409881792412 Exp[2 Pi I 11/60] + 116409881792412 Exp[2 Pi I 13/60] + 217125124690760 Exp[2 Pi I 14/60] + 116409881792412 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-71716468744160 + -59687729727040 Exp[2 Pi I/60] + 1446173155040 Exp[2 Pi I 2/60] + 43781327965760 Exp[2 Pi I 4/60] + -26765189521680 Exp[2 Pi I 5/60] + 43781327965760 Exp[2 Pi I 6/60] + 77027838472640 Exp[2 Pi I 7/60] + -1446173155040 Exp[2 Pi I 8/60] + 59687729727040 Exp[2 Pi I 9/60] + -5976943996320 Exp[2 Pi I 10/60] + 59687729727040 Exp[2 Pi I 11/60] + -77027838472640 Exp[2 Pi I 13/60] + -43781327965760 Exp[2 Pi I 14/60] + -75959742276640 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-51118237352256 + -26946565161984 Exp[2 Pi I/60] + -26289757794144 Exp[2 Pi I 2/60] + 52579515588288 Exp[2 Pi I 4/60] + -9687790080648 Exp[2 Pi I 5/60] + 52579515588288 Exp[2 Pi I 6/60] + 26946565161984 Exp[2 Pi I 7/60] + 26289757794144 Exp[2 Pi I 8/60] + 26946565161984 Exp[2 Pi I 9/60] + 1461278236032 Exp[2 Pi I 10/60] + 26946565161984 Exp[2 Pi I 11/60] + -26946565161984 Exp[2 Pi I 13/60] + -52579515588288 Exp[2 Pi I 14/60] + -26946565161984 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (14874226595744 + 2202943940288 Exp[2 Pi I/60] + 27928885948000 Exp[2 Pi I 2/60] + -21801415497920 Exp[2 Pi I 4/60] + -2552828413488 Exp[2 Pi I 5/60] + -21801415497920 Exp[2 Pi I 6/60] + 14961691721408 Exp[2 Pi I 7/60] + -27928885948000 Exp[2 Pi I 8/60] + -2202943940288 Exp[2 Pi I 9/60] + 18655647501024 Exp[2 Pi I 10/60] + -2202943940288 Exp[2 Pi I 11/60] + -14961691721408 Exp[2 Pi I 13/60] + 21801415497920 Exp[2 Pi I 14/60] + -11796043492576 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-30462232934320 + -12345859715802 Exp[2 Pi I/60] + -12206175125330 Exp[2 Pi I 2/60] + 24412350250660 Exp[2 Pi I 4/60] + 12868616340141 Exp[2 Pi I 5/60] + 24412350250660 Exp[2 Pi I 6/60] + 12345859715802 Exp[2 Pi I 7/60] + 12206175125330 Exp[2 Pi I 8/60] + 12345859715802 Exp[2 Pi I 9/60] + -6049882683660 Exp[2 Pi I 10/60] + 12345859715802 Exp[2 Pi I 11/60] + -12345859715802 Exp[2 Pi I 13/60] + -24412350250660 Exp[2 Pi I 14/60] + -12345859715802 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-11953572089976 + -9155591566752 Exp[2 Pi I/60] + -2592848910504 Exp[2 Pi I 2/60] + 11454910240848 Exp[2 Pi I 4/60] + -6251718178596 Exp[2 Pi I 5/60] + 11454910240848 Exp[2 Pi I 6/60] + 13983149187168 Exp[2 Pi I 7/60] + 2592848910504 Exp[2 Pi I 8/60] + 9155591566752 Exp[2 Pi I 9/60] + 2084631807192 Exp[2 Pi I 10/60] + 9155591566752 Exp[2 Pi I 11/60] + -13983149187168 Exp[2 Pi I 13/60] + -11454910240848 Exp[2 Pi I 14/60] + -10248802111320 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (4058288508448 + 2665248586752 Exp[2 Pi I/60] + 1745906701552 Exp[2 Pi I 2/60] + -3491813403104 Exp[2 Pi I 4/60] + 4662020717754 Exp[2 Pi I 5/60] + -3491813403104 Exp[2 Pi I 6/60] + -2665248586752 Exp[2 Pi I 7/60] + -1745906701552 Exp[2 Pi I 8/60] + -2665248586752 Exp[2 Pi I 9/60] + 566475105344 Exp[2 Pi I 10/60] + -2665248586752 Exp[2 Pi I 11/60] + 2665248586752 Exp[2 Pi I 13/60] + 3491813403104 Exp[2 Pi I 14/60] + 2665248586752 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (615788796360 + 1364548688480 Exp[2 Pi I/60] + 1140912407960 Exp[2 Pi I 2/60] + -1388580608560 Exp[2 Pi I 4/60] + 498939430980 Exp[2 Pi I 5/60] + -1388580608560 Exp[2 Pi I 6/60] + -668948955040 Exp[2 Pi I 7/60] + -1140912407960 Exp[2 Pi I 8/60] + -1364548688480 Exp[2 Pi I 9/60] + -358415365480 Exp[2 Pi I 10/60] + -1364548688480 Exp[2 Pi I 11/60] + 668948955040 Exp[2 Pi I 13/60] + 1388580608560 Exp[2 Pi I 14/60] + 1612456051160 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (473126097904 + 36060083262 Exp[2 Pi I/60] + 195936515242 Exp[2 Pi I 2/60] + -391873030484 Exp[2 Pi I 4/60] + 136645243425 Exp[2 Pi I 5/60] + -391873030484 Exp[2 Pi I 6/60] + -36060083262 Exp[2 Pi I 7/60] + -195936515242 Exp[2 Pi I 8/60] + -36060083262 Exp[2 Pi I 9/60] + 81253067420 Exp[2 Pi I 10/60] + -36060083262 Exp[2 Pi I 11/60] + 36060083262 Exp[2 Pi I 13/60] + 391873030484 Exp[2 Pi I 14/60] + 36060083262 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (-6566542194 + -41830675008 Exp[2 Pi I/60] + -6566542194 Exp[2 Pi I 2/60] + 6566542194 Exp[2 Pi I 4/60] + 29209715637 Exp[2 Pi I 5/60] + 6566542194 Exp[2 Pi I 6/60] + 20915337504 Exp[2 Pi I 7/60] + 6566542194 Exp[2 Pi I 8/60] + 41830675008 Exp[2 Pi I 9/60] + 4570049172 Exp[2 Pi I 10/60] + 41830675008 Exp[2 Pi I 11/60] + -20915337504 Exp[2 Pi I 13/60] + -6566542194 Exp[2 Pi I 14/60] + -12620959371 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (14194406400 + -25701196800 Exp[2 Pi I 2/60] + -25701196800 Exp[2 Pi I 4/60] + -34497571500 Exp[2 Pi I 5/60] + -25701196800 Exp[2 Pi I 6/60] + -48518608800 Exp[2 Pi I 7/60] + 25701196800 Exp[2 Pi I 8/60] + 5753395200 Exp[2 Pi I 10/60] + 48518608800 Exp[2 Pi I 13/60] + 25701196800 Exp[2 Pi I 14/60] + 34497571500 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (241306914960 + 409330841880 Exp[2 Pi I/60] + 241306914960 Exp[2 Pi I 2/60] + -241306914960 Exp[2 Pi I 4/60] + -202902811430 Exp[2 Pi I 5/60] + -241306914960 Exp[2 Pi I 6/60] + -204665420940 Exp[2 Pi I 7/60] + -241306914960 Exp[2 Pi I 8/60] + -409330841880 Exp[2 Pi I 9/60] + -206267888640 Exp[2 Pi I 10/60] + -409330841880 Exp[2 Pi I 11/60] + 204665420940 Exp[2 Pi I 13/60] + 241306914960 Exp[2 Pi I 14/60] + 206428030450 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-124416691200 + -203262796800 Exp[2 Pi I 2/60] + -203262796800 Exp[2 Pi I 4/60] + -908356734900 Exp[2 Pi I 5/60] + -203262796800 Exp[2 Pi I 6/60] + -761529013920 Exp[2 Pi I 7/60] + 203262796800 Exp[2 Pi I 8/60] + 163839744000 Exp[2 Pi I 10/60] + 761529013920 Exp[2 Pi I 13/60] + 203262796800 Exp[2 Pi I 14/60] + 908356734900 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (281351807610 + -1785448914240 Exp[2 Pi I/60] + 281351807610 Exp[2 Pi I 2/60] + -281351807610 Exp[2 Pi I 4/60] + 2025224349105 Exp[2 Pi I 5/60] + -281351807610 Exp[2 Pi I 6/60] + 892724457120 Exp[2 Pi I 7/60] + -281351807610 Exp[2 Pi I 8/60] + 1785448914240 Exp[2 Pi I 9/60] + 534490649820 Exp[2 Pi I 10/60] + 1785448914240 Exp[2 Pi I 11/60] + -892724457120 Exp[2 Pi I 13/60] + 281351807610 Exp[2 Pi I 14/60] + 239775434865 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-219906385920 + -263522826240 Exp[2 Pi I 2/60] + -263522826240 Exp[2 Pi I 4/60] + -5062580737776 Exp[2 Pi I 5/60] + -263522826240 Exp[2 Pi I 6/60] + -4548101086272 Exp[2 Pi I 7/60] + 263522826240 Exp[2 Pi I 8/60] + 241714606080 Exp[2 Pi I 10/60] + 4548101086272 Exp[2 Pi I 13/60] + 263522826240 Exp[2 Pi I 14/60] + 5062580737776 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-6381833893920 + -5284381670880 Exp[2 Pi I/60] + -6381833893920 Exp[2 Pi I 2/60] + 6381833893920 Exp[2 Pi I 4/60] + 1686964782840 Exp[2 Pi I 5/60] + 6381833893920 Exp[2 Pi I 6/60] + 2642190835440 Exp[2 Pi I 7/60] + 6381833893920 Exp[2 Pi I 8/60] + 5284381670880 Exp[2 Pi I 9/60] + 7913555498880 Exp[2 Pi I 10/60] + 5284381670880 Exp[2 Pi I 11/60] + -2642190835440 Exp[2 Pi I 13/60] + -6381833893920 Exp[2 Pi I 14/60] + -3597416888040 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-1657503590400 + -810947328000 Exp[2 Pi I 2/60] + -810947328000 Exp[2 Pi I 4/60] + -5783909490000 Exp[2 Pi I 5/60] + -810947328000 Exp[2 Pi I 6/60] + -5314596168000 Exp[2 Pi I 7/60] + 810947328000 Exp[2 Pi I 8/60] + 1234225459200 Exp[2 Pi I 10/60] + 5314596168000 Exp[2 Pi I 13/60] + 810947328000 Exp[2 Pi I 14/60] + 5783909490000 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (13293549510540 + -2002737360000 Exp[2 Pi I/60] + 13293549510540 Exp[2 Pi I 2/60] + -13293549510540 Exp[2 Pi I 4/60] + 2868705733530 Exp[2 Pi I 5/60] + -13293549510540 Exp[2 Pi I 6/60] + 1001368680000 Exp[2 Pi I 7/60] + -13293549510540 Exp[2 Pi I 8/60] + 2002737360000 Exp[2 Pi I 9/60] + -13124685969720 Exp[2 Pi I 10/60] + 2002737360000 Exp[2 Pi I 11/60] + -1001368680000 Exp[2 Pi I 13/60] + 13293549510540 Exp[2 Pi I 14/60] + 865968373530 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-6435034268520 Exp[2 Pi I/12] + 6435034268520 Exp[2 Pi I 3/12]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (-2695852199040 + 8633636483472 Exp[2 Pi I/60] + -2695852199040 Exp[2 Pi I 2/60] + 2695852199040 Exp[2 Pi I 4/60] + -12077137277348 Exp[2 Pi I 5/60] + 2695852199040 Exp[2 Pi I 6/60] + -4316818241736 Exp[2 Pi I 7/60] + 2695852199040 Exp[2 Pi I 8/60] + -8633636483472 Exp[2 Pi I 9/60] + -2549777493120 Exp[2 Pi I 10/60] + -8633636483472 Exp[2 Pi I 11/60] + 4316818241736 Exp[2 Pi I 13/60] + -2695852199040 Exp[2 Pi I 14/60] + -3443500793876 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (6435034268520 Exp[2 Pi I/12] + -6435034268520 Exp[2 Pi I 3/12]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-16011414582540 + -14465966236800 Exp[2 Pi I/60] + -16011414582540 Exp[2 Pi I 2/60] + 16011414582540 Exp[2 Pi I 4/60] + 6906263288730 Exp[2 Pi I 5/60] + 16011414582540 Exp[2 Pi I 6/60] + 7232983118400 Exp[2 Pi I 7/60] + 16011414582540 Exp[2 Pi I 8/60] + 14465966236800 Exp[2 Pi I 9/60] + 19270657780920 Exp[2 Pi I 10/60] + 14465966236800 Exp[2 Pi I 11/60] + -7232983118400 Exp[2 Pi I 13/60] + -16011414582540 Exp[2 Pi I 14/60] + -7559702948070 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (1657503590400 + 810947328000 Exp[2 Pi I 2/60] + 810947328000 Exp[2 Pi I 4/60] + 5783909490000 Exp[2 Pi I 5/60] + 810947328000 Exp[2 Pi I 6/60] + 5314596168000 Exp[2 Pi I 7/60] + -810947328000 Exp[2 Pi I 8/60] + -1234225459200 Exp[2 Pi I 10/60] + -5314596168000 Exp[2 Pi I 13/60] + -810947328000 Exp[2 Pi I 14/60] + -5783909490000 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (2249075250720 + -6026944282080 Exp[2 Pi I/60] + 2249075250720 Exp[2 Pi I 2/60] + -2249075250720 Exp[2 Pi I 4/60] + 635115976440 Exp[2 Pi I 5/60] + -2249075250720 Exp[2 Pi I 6/60] + 3013472141040 Exp[2 Pi I 7/60] + -2249075250720 Exp[2 Pi I 8/60] + 6026944282080 Exp[2 Pi I 9/60] + -4055603460480 Exp[2 Pi I 10/60] + 6026944282080 Exp[2 Pi I 11/60] + -3013472141040 Exp[2 Pi I 13/60] + 2249075250720 Exp[2 Pi I 14/60] + -5391828305640 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (219906385920 + 263522826240 Exp[2 Pi I 2/60] + 263522826240 Exp[2 Pi I 4/60] + 5062580737776 Exp[2 Pi I 5/60] + 263522826240 Exp[2 Pi I 6/60] + 4548101086272 Exp[2 Pi I 7/60] + -263522826240 Exp[2 Pi I 8/60] + -241714606080 Exp[2 Pi I 10/60] + -4548101086272 Exp[2 Pi I 13/60] + -263522826240 Exp[2 Pi I 14/60] + -5062580737776 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (561302913990 + -1635183493440 Exp[2 Pi I/60] + 561302913990 Exp[2 Pi I 2/60] + -561302913990 Exp[2 Pi I 4/60] + 1950658921905 Exp[2 Pi I 5/60] + -561302913990 Exp[2 Pi I 6/60] + 817591746720 Exp[2 Pi I 7/60] + -561302913990 Exp[2 Pi I 8/60] + 1635183493440 Exp[2 Pi I 9/60] + 471203319780 Exp[2 Pi I 10/60] + 1635183493440 Exp[2 Pi I 11/60] + -817591746720 Exp[2 Pi I 13/60] + 561302913990 Exp[2 Pi I 14/60] + 315475428465 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (124416691200 + 203262796800 Exp[2 Pi I 2/60] + 203262796800 Exp[2 Pi I 4/60] + 908356734900 Exp[2 Pi I 5/60] + 203262796800 Exp[2 Pi I 6/60] + 761529013920 Exp[2 Pi I 7/60] + -203262796800 Exp[2 Pi I 8/60] + -163839744000 Exp[2 Pi I 10/60] + -761529013920 Exp[2 Pi I 13/60] + -203262796800 Exp[2 Pi I 14/60] + -908356734900 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-70285074960 + 486887168280 Exp[2 Pi I/60] + -70285074960 Exp[2 Pi I 2/60] + 70285074960 Exp[2 Pi I 4/60] + -256608283430 Exp[2 Pi I 5/60] + 70285074960 Exp[2 Pi I 6/60] + -243443584140 Exp[2 Pi I 7/60] + 70285074960 Exp[2 Pi I 8/60] + -486887168280 Exp[2 Pi I 9/60] + -88846335360 Exp[2 Pi I 10/60] + -486887168280 Exp[2 Pi I 11/60] + 243443584140 Exp[2 Pi I 13/60] + -70285074960 Exp[2 Pi I 14/60] + 230278884850 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-14194406400 + 25701196800 Exp[2 Pi I 2/60] + 25701196800 Exp[2 Pi I 4/60] + 34497571500 Exp[2 Pi I 5/60] + 25701196800 Exp[2 Pi I 6/60] + 48518608800 Exp[2 Pi I 7/60] + -25701196800 Exp[2 Pi I 8/60] + -5753395200 Exp[2 Pi I 10/60] + -48518608800 Exp[2 Pi I 13/60] + -25701196800 Exp[2 Pi I 14/60] + -34497571500 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (-787223886 + -36166721088 Exp[2 Pi I/60] + -787223886 Exp[2 Pi I 2/60] + 787223886 Exp[2 Pi I 4/60] + 24715195317 Exp[2 Pi I 5/60] + 787223886 Exp[2 Pi I 6/60] + 18083360544 Exp[2 Pi I 7/60] + 787223886 Exp[2 Pi I 8/60] + 36166721088 Exp[2 Pi I 9/60] + 23475698988 Exp[2 Pi I 10/60] + 36166721088 Exp[2 Pi I 11/60] + -18083360544 Exp[2 Pi I 13/60] + -787223886 Exp[2 Pi I 14/60] + -11451525771 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (125106176 + -96997888 Exp[2 Pi I/60] + 98162688 Exp[2 Pi I 2/60] + -49081344 Exp[2 Pi I 4/60] + -49081344 Exp[2 Pi I 6/60] + -98162688 Exp[2 Pi I 8/60] + 96997888 Exp[2 Pi I 9/60] + -152049664 Exp[2 Pi I 10/60] + 96997888 Exp[2 Pi I 11/60] + 49081344 Exp[2 Pi I 14/60] + 31128295 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (2114207220 + -1862129030 Exp[2 Pi I/60] + 1753889280 Exp[2 Pi I 2/60] + -1059455610 Exp[2 Pi I 4/60] + 214090240 Exp[2 Pi I 5/60] + -1059455610 Exp[2 Pi I 6/60] + 209364480 Exp[2 Pi I 7/60] + -1753889280 Exp[2 Pi I 8/60] + 1862129030 Exp[2 Pi I 9/60] + -2826903040 Exp[2 Pi I 10/60] + 1862129030 Exp[2 Pi I 11/60] + -209364480 Exp[2 Pi I 13/60] + 1059455610 Exp[2 Pi I 14/60] + 995704070 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (2078668800 + -1270514032 Exp[2 Pi I/60] + 1544524800 Exp[2 Pi I 2/60] + -772262400 Exp[2 Pi I 4/60] + -772262400 Exp[2 Pi I 6/60] + -1544524800 Exp[2 Pi I 8/60] + 1270514032 Exp[2 Pi I 9/60] + -2612812800 Exp[2 Pi I 10/60] + 1270514032 Exp[2 Pi I 11/60] + 772262400 Exp[2 Pi I 14/60] + 1183453384 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (-13771283316 + 4103544042 Exp[2 Pi I/60] + -7398243840 Exp[2 Pi I 2/60] + -2365189398 Exp[2 Pi I 4/60] + 8956945920 Exp[2 Pi I 5/60] + -2365189398 Exp[2 Pi I 6/60] + 5853719040 Exp[2 Pi I 7/60] + 7398243840 Exp[2 Pi I 8/60] + -4103544042 Exp[2 Pi I 9/60] + 11569758720 Exp[2 Pi I 10/60] + -4103544042 Exp[2 Pi I 11/60] + -5853719040 Exp[2 Pi I 13/60] + 2365189398 Exp[2 Pi I 14/60] + -13028278794 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|"e" -> -380527235 Exp[2 Pi I/4], "m" -> -6|>,
                <|
                  "e" -> (-40166852816 + -22010688120 Exp[2 Pi I/60] + -3728584704 Exp[2 Pi I 2/60] + -45039679368 Exp[2 Pi I 4/60] + 79313215488 Exp[2 Pi I 5/60] + -45039679368 Exp[2 Pi I 6/60] + 48785258496 Exp[2 Pi I 7/60] + 3728584704 Exp[2 Pi I 8/60] + 22010688120 Exp[2 Pi I 9/60] + 9522419712 Exp[2 Pi I 10/60] + 22010688120 Exp[2 Pi I 11/60] + -48785258496 Exp[2 Pi I 13/60] + 45039679368 Exp[2 Pi I 14/60] + -67701083560 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-70674739200 + 52938974304 Exp[2 Pi I/60] + -52513843200 Exp[2 Pi I 2/60] + 26256921600 Exp[2 Pi I 4/60] + 26256921600 Exp[2 Pi I 6/60] + 52513843200 Exp[2 Pi I 8/60] + -52938974304 Exp[2 Pi I 9/60] + 88835635200 Exp[2 Pi I 10/60] + -52938974304 Exp[2 Pi I 11/60] + -26256921600 Exp[2 Pi I 14/60] + -35366666448 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (-11436565040 + -35315119320 Exp[2 Pi I/60] + 13741178880 Exp[2 Pi I 2/60] + -47533838040 Exp[2 Pi I 4/60] + 63804149760 Exp[2 Pi I 5/60] + -47533838040 Exp[2 Pi I 6/60] + 38772664320 Exp[2 Pi I 7/60] + -13741178880 Exp[2 Pi I 8/60] + 35315119320 Exp[2 Pi I 9/60] + -25031485440 Exp[2 Pi I 10/60] + 35315119320 Exp[2 Pi I 11/60] + -38772664320 Exp[2 Pi I 13/60] + 47533838040 Exp[2 Pi I 14/60] + -48571168520 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (159510374400 + -123672307200 Exp[2 Pi I/60] + 125157427200 Exp[2 Pi I 2/60] + -62578713600 Exp[2 Pi I 4/60] + -62578713600 Exp[2 Pi I 6/60] + -125157427200 Exp[2 Pi I 8/60] + 123672307200 Exp[2 Pi I 9/60] + -193863321600 Exp[2 Pi I 10/60] + 123672307200 Exp[2 Pi I 11/60] + 62578713600 Exp[2 Pi I 14/60] + 89537643910 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (41156810552 + -64334557716 Exp[2 Pi I/60] + 45891056640 Exp[2 Pi I 2/60] + -72249524204 Exp[2 Pi I 4/60] + 71083217920 Exp[2 Pi I 5/60] + -72249524204 Exp[2 Pi I 6/60] + 45891056640 Exp[2 Pi I 7/60] + -45891056640 Exp[2 Pi I 8/60] + 64334557716 Exp[2 Pi I 9/60] + -71083217920 Exp[2 Pi I 10/60] + 64334557716 Exp[2 Pi I 11/60] + -45891056640 Exp[2 Pi I 13/60] + 72249524204 Exp[2 Pi I 14/60] + -37199327308 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (75817464008 + -18443501076 Exp[2 Pi I/60] + 45891056640 Exp[2 Pi I 2/60] + 26358467564 Exp[2 Pi I 4/60] + -71083217920 Exp[2 Pi I 5/60] + 26358467564 Exp[2 Pi I 6/60] + -45891056640 Exp[2 Pi I 7/60] + -45891056640 Exp[2 Pi I 8/60] + 18443501076 Exp[2 Pi I 9/60] + -71083217920 Exp[2 Pi I 10/60] + 18443501076 Exp[2 Pi I 11/60] + 45891056640 Exp[2 Pi I 13/60] + -26358467564 Exp[2 Pi I 14/60] + 79774947252 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (-159510374400 + 123672307200 Exp[2 Pi I/60] + -125157427200 Exp[2 Pi I 2/60] + 62578713600 Exp[2 Pi I 4/60] + 62578713600 Exp[2 Pi I 6/60] + 125157427200 Exp[2 Pi I 8/60] + -123672307200 Exp[2 Pi I 9/60] + 193863321600 Exp[2 Pi I 10/60] + -123672307200 Exp[2 Pi I 11/60] + -62578713600 Exp[2 Pi I 14/60] + -89537643910 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (50209229360 + 3457545000 Exp[2 Pi I/60] + 13741178880 Exp[2 Pi I 2/60] + 33792659160 Exp[2 Pi I 4/60] + -63804149760 Exp[2 Pi I 5/60] + 33792659160 Exp[2 Pi I 6/60] + -38772664320 Exp[2 Pi I 7/60] + -13741178880 Exp[2 Pi I 8/60] + -3457545000 Exp[2 Pi I 9/60] + -25031485440 Exp[2 Pi I 10/60] + -3457545000 Exp[2 Pi I 11/60] + 38772664320 Exp[2 Pi I 13/60] + -33792659160 Exp[2 Pi I 14/60] + 54005645560 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (70674739200 + -52938974304 Exp[2 Pi I/60] + 52513843200 Exp[2 Pi I 2/60] + -26256921600 Exp[2 Pi I 4/60] + -26256921600 Exp[2 Pi I 6/60] + -52513843200 Exp[2 Pi I 8/60] + 52938974304 Exp[2 Pi I 9/60] + -88835635200 Exp[2 Pi I 10/60] + 52938974304 Exp[2 Pi I 11/60] + 26256921600 Exp[2 Pi I 14/60] + 35366666448 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (26915848400 + 26774570376 Exp[2 Pi I/60] + -3728584704 Exp[2 Pi I 2/60] + 48768264072 Exp[2 Pi I 4/60] + -79313215488 Exp[2 Pi I 5/60] + 48768264072 Exp[2 Pi I 6/60] + -48785258496 Exp[2 Pi I 7/60] + 3728584704 Exp[2 Pi I 8/60] + -26774570376 Exp[2 Pi I 9/60] + 9522419712 Exp[2 Pi I 10/60] + -26774570376 Exp[2 Pi I 11/60] + 48785258496 Exp[2 Pi I 13/60] + -48768264072 Exp[2 Pi I 14/60] + 60397390424 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|"e" -> 380527235 Exp[2 Pi I/4], "m" -> 6|>,
                <|
                  "e" -> (-5196719244 + 9957263082 Exp[2 Pi I/60] + -7398243840 Exp[2 Pi I 2/60] + 9763433238 Exp[2 Pi I 4/60] + -8956945920 Exp[2 Pi I 5/60] + 9763433238 Exp[2 Pi I 6/60] + -5853719040 Exp[2 Pi I 7/60] + 7398243840 Exp[2 Pi I 8/60] + -9957263082 Exp[2 Pi I 9/60] + 11569758720 Exp[2 Pi I 10/60] + -9957263082 Exp[2 Pi I 11/60] + 5853719040 Exp[2 Pi I 13/60] + -9763433238 Exp[2 Pi I 14/60] + 1782386166 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-2078668800 + 1270514032 Exp[2 Pi I/60] + -1544524800 Exp[2 Pi I 2/60] + 772262400 Exp[2 Pi I 4/60] + 772262400 Exp[2 Pi I 6/60] + 1544524800 Exp[2 Pi I 8/60] + -1270514032 Exp[2 Pi I 9/60] + 2612812800 Exp[2 Pi I 10/60] + -1270514032 Exp[2 Pi I 11/60] + -772262400 Exp[2 Pi I 14/60] + -1183453384 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (2466585100 + -1652764550 Exp[2 Pi I/60] + 1753889280 Exp[2 Pi I 2/60] + -694433670 Exp[2 Pi I 4/60] + -214090240 Exp[2 Pi I 5/60] + -694433670 Exp[2 Pi I 6/60] + -209364480 Exp[2 Pi I 7/60] + -1753889280 Exp[2 Pi I 8/60] + 1652764550 Exp[2 Pi I 9/60] + -2826903040 Exp[2 Pi I 10/60] + 1652764550 Exp[2 Pi I 11/60] + 209364480 Exp[2 Pi I 13/60] + 694433670 Exp[2 Pi I 14/60] + 1419158790 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (-125106176 + 96997888 Exp[2 Pi I/60] + -98162688 Exp[2 Pi I 2/60] + 49081344 Exp[2 Pi I 4/60] + 49081344 Exp[2 Pi I 6/60] + 98162688 Exp[2 Pi I 8/60] + -96997888 Exp[2 Pi I 9/60] + 152049664 Exp[2 Pi I 10/60] + -96997888 Exp[2 Pi I 11/60] + -49081344 Exp[2 Pi I 14/60] + -31128295 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (23475698988 + 18083360544 Exp[2 Pi I/60] + 787223886 Exp[2 Pi I 2/60] + 24715195317 Exp[2 Pi I 5/60] + 18083360544 Exp[2 Pi I 7/60] + -787223886 Exp[2 Pi I 8/60] + -18083360544 Exp[2 Pi I 9/60] + -23475698988 Exp[2 Pi I 10/60] + -18083360544 Exp[2 Pi I 11/60] + -18083360544 Exp[2 Pi I 13/60] + -31347030090 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (45648998400 + 48518608800 Exp[2 Pi I/60] + 25701196800 Exp[2 Pi I 2/60] + -51402393600 Exp[2 Pi I 4/60] + -34497571500 Exp[2 Pi I 5/60] + -51402393600 Exp[2 Pi I 6/60] + -48518608800 Exp[2 Pi I 7/60] + -25701196800 Exp[2 Pi I 8/60] + -48518608800 Exp[2 Pi I 9/60] + -5753395200 Exp[2 Pi I 10/60] + -48518608800 Exp[2 Pi I 11/60] + 48518608800 Exp[2 Pi I 13/60] + 51402393600 Exp[2 Pi I 14/60] + 48518608800 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (-88846335360 + -243443584140 Exp[2 Pi I/60] + 70285074960 Exp[2 Pi I 2/60] + -256608283430 Exp[2 Pi I 5/60] + -243443584140 Exp[2 Pi I 7/60] + -70285074960 Exp[2 Pi I 8/60] + 243443584140 Exp[2 Pi I 9/60] + 88846335360 Exp[2 Pi I 10/60] + 243443584140 Exp[2 Pi I 11/60] + 243443584140 Exp[2 Pi I 13/60] + 269772982720 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (242685849600 + 761529013920 Exp[2 Pi I/60] + 203262796800 Exp[2 Pi I 2/60] + -406525593600 Exp[2 Pi I 4/60] + -908356734900 Exp[2 Pi I 5/60] + -406525593600 Exp[2 Pi I 6/60] + -761529013920 Exp[2 Pi I 7/60] + -203262796800 Exp[2 Pi I 8/60] + -761529013920 Exp[2 Pi I 9/60] + -163839744000 Exp[2 Pi I 10/60] + -761529013920 Exp[2 Pi I 11/60] + 761529013920 Exp[2 Pi I 13/60] + 406525593600 Exp[2 Pi I 14/60] + 761529013920 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (471203319780 + 817591746720 Exp[2 Pi I/60] + -561302913990 Exp[2 Pi I 2/60] + 1950658921905 Exp[2 Pi I 5/60] + 817591746720 Exp[2 Pi I 7/60] + 561302913990 Exp[2 Pi I 8/60] + -817591746720 Exp[2 Pi I 9/60] + -471203319780 Exp[2 Pi I 10/60] + -817591746720 Exp[2 Pi I 11/60] + -817591746720 Exp[2 Pi I 13/60] + -3083726097090 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (285331046400 + 4548101086272 Exp[2 Pi I/60] + 263522826240 Exp[2 Pi I 2/60] + -527045652480 Exp[2 Pi I 4/60] + -5062580737776 Exp[2 Pi I 5/60] + -527045652480 Exp[2 Pi I 6/60] + -4548101086272 Exp[2 Pi I 7/60] + -263522826240 Exp[2 Pi I 8/60] + -4548101086272 Exp[2 Pi I 9/60] + -241714606080 Exp[2 Pi I 10/60] + -4548101086272 Exp[2 Pi I 11/60] + 4548101086272 Exp[2 Pi I 13/60] + 527045652480 Exp[2 Pi I 14/60] + 4548101086272 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-4055603460480 + 3013472141040 Exp[2 Pi I/60] + -2249075250720 Exp[2 Pi I 2/60] + 635115976440 Exp[2 Pi I 5/60] + 3013472141040 Exp[2 Pi I 7/60] + 2249075250720 Exp[2 Pi I 8/60] + -3013472141040 Exp[2 Pi I 9/60] + 4055603460480 Exp[2 Pi I 10/60] + -3013472141040 Exp[2 Pi I 11/60] + -3013472141040 Exp[2 Pi I 13/60] + 1743240188160 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (387669196800 + 5314596168000 Exp[2 Pi I/60] + 810947328000 Exp[2 Pi I 2/60] + -1621894656000 Exp[2 Pi I 4/60] + -5783909490000 Exp[2 Pi I 5/60] + -1621894656000 Exp[2 Pi I 6/60] + -5314596168000 Exp[2 Pi I 7/60] + -810947328000 Exp[2 Pi I 8/60] + -5314596168000 Exp[2 Pi I 9/60] + -1234225459200 Exp[2 Pi I 10/60] + -5314596168000 Exp[2 Pi I 11/60] + 5314596168000 Exp[2 Pi I 13/60] + 1621894656000 Exp[2 Pi I 14/60] + 5314596168000 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (19270657780920 + 7232983118400 Exp[2 Pi I/60] + 16011414582540 Exp[2 Pi I 2/60] + 6906263288730 Exp[2 Pi I 5/60] + 7232983118400 Exp[2 Pi I 7/60] + -16011414582540 Exp[2 Pi I 8/60] + -7232983118400 Exp[2 Pi I 9/60] + -19270657780920 Exp[2 Pi I 10/60] + -7232983118400 Exp[2 Pi I 11/60] + -7232983118400 Exp[2 Pi I 13/60] + -6579543459060 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|"e" -> -6435034268520 Exp[2 Pi I/12], "m" -> -1|>,
                <|
                  "e" -> (-2549777493120 + -4316818241736 Exp[2 Pi I/60] + 2695852199040 Exp[2 Pi I 2/60] + -12077137277348 Exp[2 Pi I 5/60] + -4316818241736 Exp[2 Pi I 7/60] + -2695852199040 Exp[2 Pi I 8/60] + 4316818241736 Exp[2 Pi I 9/60] + 2549777493120 Exp[2 Pi I 10/60] + 4316818241736 Exp[2 Pi I 11/60] + 4316818241736 Exp[2 Pi I 13/60] + 19837456312960 Exp[2 Pi I 15/60]),
                  "m" -> 0
                |>,
                <|"e" -> 6435034268520 Exp[2 Pi I/12], "m" -> 1|>,
                <|
                  "e" -> (-13124685969720 + 1001368680000 Exp[2 Pi I/60] + -13293549510540 Exp[2 Pi I 2/60] + 2868705733530 Exp[2 Pi I 5/60] + 1001368680000 Exp[2 Pi I 7/60] + 13293549510540 Exp[2 Pi I 8/60] + -1001368680000 Exp[2 Pi I 9/60] + 13124685969720 Exp[2 Pi I 10/60] + -1001368680000 Exp[2 Pi I 11/60] + -1001368680000 Exp[2 Pi I 13/60] + -4736042787060 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (-387669196800 + -5314596168000 Exp[2 Pi I/60] + -810947328000 Exp[2 Pi I 2/60] + 1621894656000 Exp[2 Pi I 4/60] + 5783909490000 Exp[2 Pi I 5/60] + 1621894656000 Exp[2 Pi I 6/60] + 5314596168000 Exp[2 Pi I 7/60] + 810947328000 Exp[2 Pi I 8/60] + 5314596168000 Exp[2 Pi I 9/60] + 1234225459200 Exp[2 Pi I 10/60] + 5314596168000 Exp[2 Pi I 11/60] + -5314596168000 Exp[2 Pi I 13/60] + -1621894656000 Exp[2 Pi I 14/60] + -5314596168000 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (7913555498880 + 2642190835440 Exp[2 Pi I/60] + 6381833893920 Exp[2 Pi I 2/60] + 1686964782840 Exp[2 Pi I 5/60] + 2642190835440 Exp[2 Pi I 7/60] + -6381833893920 Exp[2 Pi I 8/60] + -2642190835440 Exp[2 Pi I 9/60] + -7913555498880 Exp[2 Pi I 10/60] + -2642190835440 Exp[2 Pi I 11/60] + -2642190835440 Exp[2 Pi I 13/60] + -731738730240 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-285331046400 + -4548101086272 Exp[2 Pi I/60] + -263522826240 Exp[2 Pi I 2/60] + 527045652480 Exp[2 Pi I 4/60] + 5062580737776 Exp[2 Pi I 5/60] + 527045652480 Exp[2 Pi I 6/60] + 4548101086272 Exp[2 Pi I 7/60] + 263522826240 Exp[2 Pi I 8/60] + 4548101086272 Exp[2 Pi I 9/60] + 241714606080 Exp[2 Pi I 10/60] + 4548101086272 Exp[2 Pi I 11/60] + -4548101086272 Exp[2 Pi I 13/60] + -527045652480 Exp[2 Pi I 14/60] + -4548101086272 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (534490649820 + 892724457120 Exp[2 Pi I/60] + -281351807610 Exp[2 Pi I 2/60] + 2025224349105 Exp[2 Pi I 5/60] + 892724457120 Exp[2 Pi I 7/60] + 281351807610 Exp[2 Pi I 8/60] + -892724457120 Exp[2 Pi I 9/60] + -534490649820 Exp[2 Pi I 10/60] + -892724457120 Exp[2 Pi I 11/60] + -892724457120 Exp[2 Pi I 13/60] + -3157724241090 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (-242685849600 + -761529013920 Exp[2 Pi I/60] + -203262796800 Exp[2 Pi I 2/60] + 406525593600 Exp[2 Pi I 4/60] + 908356734900 Exp[2 Pi I 5/60] + 406525593600 Exp[2 Pi I 6/60] + 761529013920 Exp[2 Pi I 7/60] + 203262796800 Exp[2 Pi I 8/60] + 761529013920 Exp[2 Pi I 9/60] + 163839744000 Exp[2 Pi I 10/60] + 761529013920 Exp[2 Pi I 11/60] + -761529013920 Exp[2 Pi I 13/60] + -406525593600 Exp[2 Pi I 14/60] + -761529013920 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (-206267888640 + -204665420940 Exp[2 Pi I/60] + -241306914960 Exp[2 Pi I 2/60] + -202902811430 Exp[2 Pi I 5/60] + -204665420940 Exp[2 Pi I 7/60] + 241306914960 Exp[2 Pi I 8/60] + 204665420940 Exp[2 Pi I 9/60] + 206267888640 Exp[2 Pi I 10/60] + 204665420940 Exp[2 Pi I 11/60] + 204665420940 Exp[2 Pi I 13/60] + 201140201920 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-45648998400 + -48518608800 Exp[2 Pi I/60] + -25701196800 Exp[2 Pi I 2/60] + 51402393600 Exp[2 Pi I 4/60] + 34497571500 Exp[2 Pi I 5/60] + 51402393600 Exp[2 Pi I 6/60] + 48518608800 Exp[2 Pi I 7/60] + 25701196800 Exp[2 Pi I 8/60] + 48518608800 Exp[2 Pi I 9/60] + 5753395200 Exp[2 Pi I 10/60] + 48518608800 Exp[2 Pi I 11/60] + -48518608800 Exp[2 Pi I 13/60] + -51402393600 Exp[2 Pi I 14/60] + -48518608800 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (4570049172 + 20915337504 Exp[2 Pi I/60] + 6566542194 Exp[2 Pi I 2/60] + 29209715637 Exp[2 Pi I 5/60] + 20915337504 Exp[2 Pi I 7/60] + -6566542194 Exp[2 Pi I 8/60] + -20915337504 Exp[2 Pi I 9/60] + -4570049172 Exp[2 Pi I 10/60] + -20915337504 Exp[2 Pi I 11/60] + -20915337504 Exp[2 Pi I 13/60] + -37504093770 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 4
            |>,
            <|
              "components" -> {
                <|
                  "e" -> (358442650082 + -195936515242 Exp[2 Pi I 2/60] + -195936515242 Exp[2 Pi I 4/60] + 136645243425 Exp[2 Pi I 5/60] + -195936515242 Exp[2 Pi I 6/60] + -36060083262 Exp[2 Pi I 7/60] + 195936515242 Exp[2 Pi I 8/60] + -81253067420 Exp[2 Pi I 10/60] + 36060083262 Exp[2 Pi I 13/60] + 195936515242 Exp[2 Pi I 14/60] + -136645243425 Exp[2 Pi I 15/60]),
                  "m" -> -10
                |>,
                <|
                  "e" -> (883538977080 + 695599733440 Exp[2 Pi I/60] + 1140912407960 Exp[2 Pi I 2/60] + 247668200600 Exp[2 Pi I 4/60] + -498939430980 Exp[2 Pi I 5/60] + 247668200600 Exp[2 Pi I 6/60] + 668948955040 Exp[2 Pi I 7/60] + -1140912407960 Exp[2 Pi I 8/60] + -695599733440 Exp[2 Pi I 9/60] + -358415365480 Exp[2 Pi I 10/60] + -695599733440 Exp[2 Pi I 11/60] + -668948955040 Exp[2 Pi I 13/60] + -247668200600 Exp[2 Pi I 14/60] + 1442446527100 Exp[2 Pi I 15/60]),
                  "m" -> -9
                |>,
                <|
                  "e" -> (2878856912240 + -1745906701552 Exp[2 Pi I 2/60] + -1745906701552 Exp[2 Pi I 4/60] + 4662020717754 Exp[2 Pi I 5/60] + -1745906701552 Exp[2 Pi I 6/60] + -2665248586752 Exp[2 Pi I 7/60] + 1745906701552 Exp[2 Pi I 8/60] + -566475105344 Exp[2 Pi I 10/60] + 2665248586752 Exp[2 Pi I 13/60] + 1745906701552 Exp[2 Pi I 14/60] + -4662020717754 Exp[2 Pi I 15/60]),
                  "m" -> -8
                |>,
                <|
                  "e" -> (7276091372280 + 4827557620416 Exp[2 Pi I/60] + -2592848910504 Exp[2 Pi I 2/60] + -8862061330344 Exp[2 Pi I 4/60] + 6251718178596 Exp[2 Pi I 5/60] + -8862061330344 Exp[2 Pi I 6/60] + -13983149187168 Exp[2 Pi I 7/60] + 2592848910504 Exp[2 Pi I 8/60] + -4827557620416 Exp[2 Pi I 9/60] + 2084631807192 Exp[2 Pi I 10/60] + -4827557620416 Exp[2 Pi I 11/60] + 13983149187168 Exp[2 Pi I 13/60] + 8862061330344 Exp[2 Pi I 14/60] + -2517371102748 Exp[2 Pi I 15/60]),
                  "m" -> -7
                |>,
                <|
                  "e" -> (-24305940492650 + 12206175125330 Exp[2 Pi I 2/60] + 12206175125330 Exp[2 Pi I 4/60] + 12868616340141 Exp[2 Pi I 5/60] + 12206175125330 Exp[2 Pi I 6/60] + 12345859715802 Exp[2 Pi I 7/60] + -12206175125330 Exp[2 Pi I 8/60] + 6049882683660 Exp[2 Pi I 10/60] + -12345859715802 Exp[2 Pi I 13/60] + -12206175125330 Exp[2 Pi I 14/60] + -12868616340141 Exp[2 Pi I 15/60]),
                  "m" -> -6
                |>,
                <|
                  "e" -> (-5600988148768 + 17164635661696 Exp[2 Pi I/60] + 27928885948000 Exp[2 Pi I 2/60] + -6127470450080 Exp[2 Pi I 4/60] + 2552828413488 Exp[2 Pi I 5/60] + -6127470450080 Exp[2 Pi I 6/60] + -14961691721408 Exp[2 Pi I 7/60] + -27928885948000 Exp[2 Pi I 8/60] + -17164635661696 Exp[2 Pi I 9/60] + 18655647501024 Exp[2 Pi I 10/60] + -17164635661696 Exp[2 Pi I 11/60] + 14961691721408 Exp[2 Pi I 13/60] + 6127470450080 Exp[2 Pi I 14/60] + 612819815344 Exp[2 Pi I 15/60]),
                  "m" -> -5
                |>,
                <|
                  "e" -> (-23367201322080 + 26289757794144 Exp[2 Pi I 2/60] + 26289757794144 Exp[2 Pi I 4/60] + -9687790080648 Exp[2 Pi I 5/60] + 26289757794144 Exp[2 Pi I 6/60] + 26946565161984 Exp[2 Pi I 7/60] + -26289757794144 Exp[2 Pi I 8/60] + -1461278236032 Exp[2 Pi I 10/60] + -26946565161984 Exp[2 Pi I 13/60] + -26289757794144 Exp[2 Pi I 14/60] + 9687790080648 Exp[2 Pi I 15/60]),
                  "m" -> -4
                |>,
                <|
                  "e" -> (79139585895520 + 17340108745600 Exp[2 Pi I/60] + 1446173155040 Exp[2 Pi I 2/60] + -45227501120800 Exp[2 Pi I 4/60] + 26765189521680 Exp[2 Pi I 5/60] + -45227501120800 Exp[2 Pi I 6/60] + -77027838472640 Exp[2 Pi I 7/60] + -1446173155040 Exp[2 Pi I 8/60] + -17340108745600 Exp[2 Pi I 9/60] + -5976943996320 Exp[2 Pi I 10/60] + -17340108745600 Exp[2 Pi I 11/60] + 77027838472640 Exp[2 Pi I 13/60] + 45227501120800 Exp[2 Pi I 14/60] + -25697093325680 Exp[2 Pi I 15/60]),
                  "m" -> -3
                |>,
                <|
                  "e" -> (150719625951700 + -108562562345380 Exp[2 Pi I 2/60] + -108562562345380 Exp[2 Pi I 4/60] + 70640071936434 Exp[2 Pi I 5/60] + -108562562345380 Exp[2 Pi I 6/60] + -116409881792412 Exp[2 Pi I 7/60] + 108562562345380 Exp[2 Pi I 8/60] + -21078531803160 Exp[2 Pi I 10/60] + 116409881792412 Exp[2 Pi I 13/60] + 108562562345380 Exp[2 Pi I 14/60] + -70640071936434 Exp[2 Pi I 15/60]),
                  "m" -> -2
                |>,
                <|
                  "e" -> (-50359274791280 + -158487593472 Exp[2 Pi I/60] + -39412193140528 Exp[2 Pi I 2/60] + 62526598111952 Exp[2 Pi I 4/60] + -6225209644472 Exp[2 Pi I 5/60] + 62526598111952 Exp[2 Pi I 6/60] + -34563054000384 Exp[2 Pi I 7/60] + 39412193140528 Exp[2 Pi I 8/60] + 158487593472 Exp[2 Pi I 9/60] + -34153951271856 Exp[2 Pi I 10/60] + 158487593472 Exp[2 Pi I 11/60] + 34563054000384 Exp[2 Pi I 13/60] + -62526598111952 Exp[2 Pi I 14/60] + -14495514331064 Exp[2 Pi I 15/60]),
                  "m" -> -1
                |>,
                <|
                  "e" -> (247783929998748 Exp[2 Pi I/12] + -247783929998748 Exp[2 Pi I 3/12]),
                  "m" -> 0
                |>,
                <|
                  "e" -> (51579516461200 + 158487593472 Exp[2 Pi I/60] + 62526598111952 Exp[2 Pi I 2/60] + -39412193140528 Exp[2 Pi I 4/60] + 14337026737592 Exp[2 Pi I 5/60] + -39412193140528 Exp[2 Pi I 6/60] + -34721541593856 Exp[2 Pi I 7/60] + -62526598111952 Exp[2 Pi I 8/60] + -158487593472 Exp[2 Pi I 9/60] + 21986627951184 Exp[2 Pi I 10/60] + -158487593472 Exp[2 Pi I 11/60] + 34721541593856 Exp[2 Pi I 13/60] + 39412193140528 Exp[2 Pi I 14/60] + 6383697237944 Exp[2 Pi I 15/60]),
                  "m" -> 1
                |>,
                <|
                  "e" -> (98677624567340 + -17219477472860 Exp[2 Pi I 2/60] + -17219477472860 Exp[2 Pi I 4/60] + -1039306814286 Exp[2 Pi I 5/60] + -17219477472860 Exp[2 Pi I 6/60] + 16893143464548 Exp[2 Pi I 7/60] + 17219477472860 Exp[2 Pi I 8/60] + -40729073547240 Exp[2 Pi I 10/60] + -16893143464548 Exp[2 Pi I 13/60] + 17219477472860 Exp[2 Pi I 14/60] + 1039306814286 Exp[2 Pi I 15/60]),
                  "m" -> 2
                |>,
                <|
                  "e" -> (32465911619680 + -17340108745600 Exp[2 Pi I/60] + -45227501120800 Exp[2 Pi I 2/60] + 1446173155040 Exp[2 Pi I 4/60] + 43037202071280 Exp[2 Pi I 5/60] + 1446173155040 Exp[2 Pi I 6/60] + -59687729727040 Exp[2 Pi I 7/60] + 45227501120800 Exp[2 Pi I 8/60] + 17340108745600 Exp[2 Pi I 9/60] + -27935140778400 Exp[2 Pi I 10/60] + 17340108745600 Exp[2 Pi I 11/60] + 59687729727040 Exp[2 Pi I 13/60] + -1446173155040 Exp[2 Pi I 14/60] + -44105298267280 Exp[2 Pi I 15/60]),
                  "m" -> 3
                |>,
                <|
                  "e" -> (-75601786653600 + 25433071456416 Exp[2 Pi I 2/60] + 25433071456416 Exp[2 Pi I 4/60] + 1408289678712 Exp[2 Pi I 5/60] + 25433071456416 Exp[2 Pi I 6/60] + 17570754929664 Exp[2 Pi I 7/60] + -25433071456416 Exp[2 Pi I 8/60] + 25084357598592 Exp[2 Pi I 10/60] + -17570754929664 Exp[2 Pi I 13/60] + -25433071456416 Exp[2 Pi I 14/60] + -1408289678712 Exp[2 Pi I 15/60]),
                  "m" -> 4
                |>,
                <|
                  "e" -> (-39657344546848 + -17164635661696 Exp[2 Pi I/60] + -6127470450080 Exp[2 Pi I 2/60] + 27928885948000 Exp[2 Pi I 4/60] + 16551815846352 Exp[2 Pi I 5/60] + 27928885948000 Exp[2 Pi I 6/60] + 2202943940288 Exp[2 Pi I 7/60] + 6127470450080 Exp[2 Pi I 8/60] + 17164635661696 Exp[2 Pi I 9/60] + -6927188902176 Exp[2 Pi I 10/60] + 17164635661696 Exp[2 Pi I 11/60] + -2202943940288 Exp[2 Pi I 13/60] + -27928885948000 Exp[2 Pi I 14/60] + -19717464075184 Exp[2 Pi I 15/60]),
                  "m" -> 5
                |>,
                <|
                  "e" -> (-23179431831190 + 11424005134510 Exp[2 Pi I 2/60] + 11424005134510 Exp[2 Pi I 4/60] + 14455314729261 Exp[2 Pi I 5/60] + 11424005134510 Exp[2 Pi I 6/60] + 9048439815642 Exp[2 Pi I 7/60] + -11424005134510 Exp[2 Pi I 8/60] + 5877713348340 Exp[2 Pi I 10/60] + -9048439815642 Exp[2 Pi I 13/60] + -11424005134510 Exp[2 Pi I 14/60] + -14455314729261 Exp[2 Pi I 15/60]),
                  "m" -> 6
                |>,
                <|
                  "e" -> (1006878952440 + -4827557620416 Exp[2 Pi I/60] + -8862061330344 Exp[2 Pi I 2/60] + -2592848910504 Exp[2 Pi I 4/60] + 7344928723164 Exp[2 Pi I 5/60] + -2592848910504 Exp[2 Pi I 6/60] + -9155591566752 Exp[2 Pi I 7/60] + 8862061330344 Exp[2 Pi I 8/60] + 4827557620416 Exp[2 Pi I 9/60] + -498661849128 Exp[2 Pi I 10/60] + 4827557620416 Exp[2 Pi I 11/60] + 9155591566752 Exp[2 Pi I 13/60] + 2592848910504 Exp[2 Pi I 14/60] + -11079275799012 Exp[2 Pi I 15/60]),
                  "m" -> 7
                |>,
                <|
                  "e" -> (2942848262800 + -1296612666128 Exp[2 Pi I 2/60] + -1296612666128 Exp[2 Pi I 4/60] + 2450247487674 Exp[2 Pi I 5/60] + -1296612666128 Exp[2 Pi I 6/60] + 46582699008 Exp[2 Pi I 7/60] + 1296612666128 Exp[2 Pi I 8/60] + -823117798336 Exp[2 Pi I 10/60] + -46582699008 Exp[2 Pi I 13/60] + 1296612666128 Exp[2 Pi I 14/60] + -2450247487674 Exp[2 Pi I 15/60]),
                  "m" -> 8
                |>,
                <|
                  "e" -> (-9705230280 + -695599733440 Exp[2 Pi I/60] + 247668200600 Exp[2 Pi I 2/60] + 1140912407960 Exp[2 Pi I 4/60] + -746846793660 Exp[2 Pi I 5/60] + 1140912407960 Exp[2 Pi I 6/60] + 1364548688480 Exp[2 Pi I 7/60] + -247668200600 Exp[2 Pi I 8/60] + 695599733440 Exp[2 Pi I 9/60] + -772791812200 Exp[2 Pi I 10/60] + 695599733440 Exp[2 Pi I 11/60] + -1364548688480 Exp[2 Pi I 13/60] + -1140912407960 Exp[2 Pi I 14/60] + -196660302460 Exp[2 Pi I 15/60]),
                  "m" -> 9
                |>,
                <|
                  "e" -> (433368636958 + -204659012438 Exp[2 Pi I 2/60] + -204659012438 Exp[2 Pi I 4/60] + 243451604385 Exp[2 Pi I 5/60] + -204659012438 Exp[2 Pi I 6/60] + -270302421822 Exp[2 Pi I 7/60] + 204659012438 Exp[2 Pi I 8/60] + -114354812260 Exp[2 Pi I 10/60] + 270302421822 Exp[2 Pi I 13/60] + 204659012438 Exp[2 Pi I 14/60] + -243451604385 Exp[2 Pi I 15/60]),
                  "m" -> 10
                |>
              },
              "mu" -> 5
            |>
          }
        |>
      },
      "vector_count" -> 121
    |>,
    "from" -> "rotation/Ih#/subduction_basis",
    "full_set" -> "rotation/Ih#/subduction_basis/full_set",
    "status" -> "split"
  |>,
  "subduction_corepresentations" -> <|
    "J_max" -> 6,
    "g" -> {
      <|"A1" -> 1, "G" -> 0, "H" -> 0, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 0, "T1" -> 1, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 1, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 1, "H" -> 0, "T1" -> 0, "T2" -> 1|>,
      <|"A1" -> 0, "G" -> 1, "H" -> 1, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 1, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 1, "G" -> 1, "H" -> 1, "T1" -> 1, "T2" -> 0|>
    },
    "u" -> {
      <|"A1" -> 1, "G" -> 0, "H" -> 0, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 0, "T1" -> 1, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 1, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 1, "H" -> 0, "T1" -> 0, "T2" -> 1|>,
      <|"A1" -> 0, "G" -> 1, "H" -> 1, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "G" -> 0, "H" -> 1, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 1, "G" -> 1, "H" -> 1, "T1" -> 1, "T2" -> 0|>
    }
  |>,
  "subduction_o3" -> "rotation/I#/subduction_o3",
  "subgroup_lattice" -> <|
    "lattice" -> "rotation/Ih#/subgroup_lattice",
    "nodes" -> {
      <|
        "magnetic_type" -> "I",
        "node" -> "n00",
        "record" -> "rotation/C1#",
        "symbol" -> "C_1"
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n01",
        "record" -> "rotation/C2#",
        "symbol" -> "C_2"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n02",
        "record" -> "magnetic/S2-C1#",
        "symbol" -> "S_2(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n03",
        "record" -> "magnetic/C1v-C1#",
        "symbol" -> "C_1v(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n04",
        "record" -> "rotation/C3#",
        "symbol" -> "C_3"
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n05",
        "record" -> "rotation/D2#",
        "symbol" -> "D_2"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n06",
        "record" -> "magnetic/C2h-C2#",
        "symbol" -> "C_2h(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n07",
        "record" -> "magnetic/C2v-C2#",
        "symbol" -> "C_2v(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n08",
        "record" -> "rotation/C5#",
        "symbol" -> "C_5"
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n09",
        "record" -> "rotation/D3#",
        "symbol" -> "D_3"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n10",
        "record" -> "magnetic/S6-C3#",
        "symbol" -> "S_6(C_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n04"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n11",
        "record" -> "magnetic/C3v-C3#",
        "symbol" -> "C_3v(C_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n04"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n12",
        "record" -> "magnetic/D2h-D2#",
        "symbol" -> "D_2h(D_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n05"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n13",
        "record" -> "rotation/D5#",
        "symbol" -> "D_5"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n14",
        "record" -> "magnetic/S10-C5#",
        "symbol" -> "S_10(C_5)",
        "unitary" -> <|"member" -> 0, "node" -> "n08"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n15",
        "record" -> "magnetic/C5v-C5#",
        "symbol" -> "C_5v(C_5)",
        "unitary" -> <|"member" -> 0, "node" -> "n08"|>
      |>,
      <|"magnetic_type" -> "I", "node" -> "n16", "record" -> "rotation/T#", "symbol" -> "T"|>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n17",
        "record" -> "magnetic/D3d-D3#",
        "symbol" -> "D_3d(D_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n09"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n18",
        "record" -> "magnetic/D5d-D5#",
        "symbol" -> "D_5d(D_5)",
        "unitary" -> <|"member" -> 0, "node" -> "n13"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n19",
        "record" -> "magnetic/Th-T#",
        "symbol" -> "T_h(T)",
        "unitary" -> <|"member" -> 0, "node" -> "n16"|>
      |>,
      <|"magnetic_type" -> "I", "node" -> "n20", "record" -> "rotation/I#", "symbol" -> "I"|>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n21",
        "record" -> "magnetic/Ih-I#",
        "symbol" -> "I_h(I)",
        "unitary" -> <|"member" -> 0, "node" -> "n20"|>
      |>
    }
  |>,
  "symmetrized_powers" -> {
    <|
      "antisymmetrized_square" -> {},
      "corepresentation" -> "A1",
      "symmetrized_cube" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>},
      "symmetrized_square" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
    |>,
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>},
      "corepresentation" -> "T1",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 1|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "H", "multiplicity" -> 1|>
      }
    |>,
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>},
      "corepresentation" -> "T2",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 1|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "H", "multiplicity" -> 1|>
      }
    |>,
    <|
      "antisymmetrized_square" -> {
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>
      },
      "corepresentation" -> "G",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 2|>,
        <|"corepresentation" -> "H", "multiplicity" -> 1|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 1|>,
        <|"corepresentation" -> "H", "multiplicity" -> 1|>
      }
    |>,
    <|
      "antisymmetrized_square" -> {
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 1|>
      },
      "corepresentation" -> "H",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 2|>,
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 3|>,
        <|"corepresentation" -> "H", "multiplicity" -> 3|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "G", "multiplicity" -> 1|>,
        <|"corepresentation" -> "H", "multiplicity" -> 2|>
      }
    |>
  },
  "unitary_irreps" -> "rotation/I#/character_table/irreps",
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 2, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 2, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 0, "2,2" -> 2, "3,1" -> 0|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 0, "2,2" -> 2, "3,1" -> 0|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "A1",
      "series" -> <|
        "axial_even" -> <|
          "denominator" -> {2, 6, 10},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "axial_odd" -> <|"denominator" -> {2, 6, 10}, "numerator" -> {1}|>,
        "polar_even" -> <|"denominator" -> {2, 6, 10}, "numerator" -> {1}|>,
        "polar_odd" -> <|
          "denominator" -> {2, 6, 10},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 1, "1,3" -> 1, "2,1" -> 2, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "T1",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "T2",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 1, 0, 0, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 1, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 6, "2,1" -> 3, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 6, "2,1" -> 3, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 2, "2,1" -> 3, "2,2" -> 8, "3,1" -> 2|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 2, "2,1" -> 2, "2,2" -> 8, "3,1" -> 2|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "G",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 3}, "numerator" -> {1, 0, 0, 0, 1}|>,
        "axial_odd" -> <|
          "denominator" -> {2, 2, 30},
          "numerator" -> {1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1}
        |>,
        "polar_even" -> <|
          "denominator" -> {2, 2, 30},
          "numerator" -> {1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1}
        |>,
        "polar_odd" -> <|"denominator" -> {2, 2, 3}, "numerator" -> {1, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 4, "2,1" -> 4, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 4, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "H",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 1, "1,3" -> 1, "2,1" -> 2, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 4, "2,1" -> 4, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 4, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>
      |>
    |>
  }
|>;
