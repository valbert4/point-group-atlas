(* I-1p (I1'): data/json/I-1p.json as a Wolfram Language association. *)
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
      "N" -> "rotation/I#/clebsch_gordan/products/0/couplings/0",
      "case" -> "a",
      "irrep" -> "A1"
    |>,
    <|
      "N" -> "rotation/I#/clebsch_gordan/products/5/couplings/0",
      "case" -> "a",
      "irrep" -> "T1"
    |>,
    <|
      "N" -> "rotation/I#/clebsch_gordan/products/9/couplings/0",
      "case" -> "a",
      "irrep" -> "T2"
    |>,
    <|
      "N" -> "rotation/I#/clebsch_gordan/products/12/couplings/0",
      "case" -> "a",
      "irrep" -> "G"
    |>,
    <|
      "N" -> "rotation/I#/clebsch_gordan/products/14/couplings/0",
      "case" -> "a",
      "irrep" -> "H"
    |>
  },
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
    "G" -> "rotation/I#",
    "abstract_type" -> "Z_2 x A_5",
    "alternative_names" -> {<|"source" -> "ChenGuLiuWen2013", "symbol" -> "I x Z_2^T"|>},
    "centralizer" -> <|"normalizer_index" -> 60, "symbol" -> "C_i1'"|>,
    "gap_smallgroup_id" -> {120, 35},
    "hermann_mauguin" -> "5321'",
    "images" -> <|
      "axial_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/I#"|>,
      "axial_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Ih#"|>,
      "polar_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/I#"|>,
      "polar_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Ih#"|>
    |>,
    "magnetic_type" -> "II",
    "normalizer" -> <|"index" -> 2, "symbol" -> "I_h1'"|>,
    "preimage" -> "magnetic-double/2I-1p#",
    "symbol" -> "I1'",
    "symmetry_number" -> "rotation/I#/group/symmetry_number"
  |>,
  "invariants" -> <|
    "bases" -> "rotation/I#/subduction_basis",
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
        "multiplicity" -> "rotation/I#/subduction_o3/parities/g/table/0/A1"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/u/table/1/A1"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/g/table/2/A1"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/u/table/3/A1"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/g/table/4/A1"
      |>,
      <|
        "J" -> 0,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/u/table/0/A1"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/g/table/1/A1"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/u/table/2/A1"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/g/table/3/A1"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/I#/subduction_o3/parities/u/table/4/A1"
      |>
    },
    "rings" -> <|
      "axial_even" -> "rotation/I#/invariants",
      "axial_odd" -> "rotation/Ih#/invariants",
      "polar_even" -> "rotation/I#/invariants",
      "polar_odd" -> "rotation/Ih#/invariants"
    |>,
    "two_vectors" -> <|
      "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
      "kinds" -> {"polar_even", "axial_odd"},
      "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
    |>,
    "vector_pairs" -> {
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_even", "polar_even"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_even", "polar_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_even", "axial_even"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_odd", "polar_odd"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_odd", "axial_even"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_odd", "axial_odd"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/2/counts",
        "kinds" -> {"axial_even", "axial_even"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/2/polynomials"
      |>,
      <|
        "counts" -> "rotation/Ih#/invariants/vector_pairs/1/counts",
        "kinds" -> {"axial_even", "axial_odd"},
        "polynomials" -> "rotation/Ih#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/I#/invariants/vector_pairs/2/counts",
        "kinds" -> {"axial_odd", "axial_odd"},
        "polynomials" -> "rotation/I#/invariants/vector_pairs/2/polynomials"
      |>
    }
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/I-1p.json.gz",
    "levels" -> {
      <|
        "case" -> "a",
        "dimension" -> 1,
        "kramers" -> False,
        "level" -> "A1",
        "operators" -> <|"even" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}, "odd" -> {}|>,
        "properties" -> <|
          "first_rank_splitting" -> <||>,
          "g_matrix_rank" -> 0,
          "operator_span" -> 0,
          "splits_first_order" -> <||>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 0, 0, 0}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|
            "denominator" -> {6, 10},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "electric-toroidal" -> <|
            "denominator" -> {6, 10},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "magnetic" -> <|"denominator" -> {1, 1}, "numerator" -> {}|>,
          "magnetic-toroidal" -> <|"denominator" -> {1, 1}, "numerator" -> {}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "T1",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 1|>
          },
          "odd" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "magnetic" -> <|"count" -> {0, 1, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 5}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 5}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "T2",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 1|>
          },
          "odd" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 3|>,
          "g_matrix_rank" -> 0,
          "operator_span" -> 0,
          "splits_first_order" -> <|"electric" -> {2}, "electric-toroidal" -> {2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "magnetic" -> <|"count" -> {0, 0, 0, 1, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 5}, "numerator" -> {0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 5}, "numerator" -> {0, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 4,
        "kramers" -> False,
        "level" -> "G",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "G", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 1|>
          },
          "odd" -> {
            <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "T2", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 1, 2}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 1, 1, 2}|>,
          "magnetic" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 3}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 3}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 5}, "numerator" -> {0, 1, 0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 5}, "numerator" -> {0, 1, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 5,
        "kramers" -> False,
        "level" -> "H",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "G", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 2|>
          },
          "odd" -> {
            <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
            <|"corepresentation" -> "G", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "magnetic" -> <|"count" -> {0, 1, 0, 2, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 2, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 2}, "numerator" -> {1, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 2}, "numerator" -> {1, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 3}, "numerator" -> {0, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 3}, "numerator" -> {0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "D(1)",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 1|>
          },
          "odd" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 1, 0, 1}|>,
          "magnetic" -> <|"count" -> {0, 1, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 0, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 5}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 5}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 5,
        "kramers" -> False,
        "level" -> "D(2)",
        "operators" -> <|
          "even" -> {
            <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "G", "multiplicity" -> 1|>,
            <|"corepresentation" -> "H", "multiplicity" -> 2|>
          },
          "odd" -> {
            <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
            <|"corepresentation" -> "T2", "multiplicity" -> 1|>,
            <|"corepresentation" -> "G", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "magnetic" -> <|"count" -> {0, 1, 0, 2, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 2, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 2}, "numerator" -> {1, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 2}, "numerator" -> {1, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 3}, "numerator" -> {0, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 3}, "numerator" -> {0, 1, 0, 1}|>
        |>
      |>
    }
  |>,
  "permutation_representations" -> "rotation/I#/permutation_representations",
  "schema" -> "point-group-atlas/magnetic/group/1",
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
    "nodes" -> {
      <|
        "centralizer" -> "n21",
        "class_size" -> 1,
        "covers" -> {},
        "id" -> "n00",
        "magnetic_type" -> "I",
        "node" -> "n00",
        "normal" -> True,
        "normalizer" -> "n21",
        "order" -> 1,
        "record" -> "rotation/C1#",
        "symbol" -> "C_1"
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 15,
        "covers" -> {"n00"},
        "id" -> "n01",
        "magnetic_type" -> "I",
        "node" -> "n01",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 2,
        "record" -> "rotation/C2#",
        "symbol" -> "C_2"
      |>,
      <|
        "centralizer" -> "n21",
        "class_size" -> 1,
        "covers" -> {"n00"},
        "id" -> "n02",
        "magnetic_type" -> "II",
        "node" -> "n00",
        "normal" -> True,
        "normalizer" -> "n21",
        "order" -> 2,
        "record" -> "magnetic/C1-1p#",
        "symbol" -> "C_11'"
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 15,
        "covers" -> {"n00"},
        "id" -> "n03",
        "magnetic_type" -> "III",
        "node" -> "n01",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 2,
        "record" -> "magnetic/C2-C1#",
        "symbol" -> "C_2(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "centralizer" -> "n10",
        "class_size" -> 10,
        "covers" -> {"n00"},
        "id" -> "n04",
        "magnetic_type" -> "I",
        "node" -> "n02",
        "normal" -> False,
        "normalizer" -> "n17",
        "order" -> 3,
        "record" -> "rotation/C3#",
        "symbol" -> "C_3"
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 5,
        "covers" -> {"n01"},
        "id" -> "n05",
        "magnetic_type" -> "I",
        "node" -> "n03",
        "normal" -> False,
        "normalizer" -> "n19",
        "order" -> 4,
        "record" -> "rotation/D2#",
        "symbol" -> "D_2"
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 15,
        "covers" -> {"n01", "n02", "n03"},
        "id" -> "n06",
        "magnetic_type" -> "II",
        "node" -> "n01",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 4,
        "record" -> "magnetic/C2-1p#",
        "symbol" -> "C_21'"
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 15,
        "covers" -> {"n01", "n03"},
        "id" -> "n07",
        "magnetic_type" -> "III",
        "node" -> "n03",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 4,
        "record" -> "magnetic/D2-C2#",
        "symbol" -> "D_2(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "centralizer" -> "n14",
        "class_size" -> 6,
        "covers" -> {"n00"},
        "id" -> "n08",
        "magnetic_type" -> "I",
        "node" -> "n04",
        "normal" -> False,
        "normalizer" -> "n18",
        "order" -> 5,
        "record" -> "rotation/C5#",
        "symbol" -> "C_5"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 10,
        "covers" -> {"n01", "n04"},
        "id" -> "n09",
        "magnetic_type" -> "I",
        "node" -> "n05",
        "normal" -> False,
        "normalizer" -> "n17",
        "order" -> 6,
        "record" -> "rotation/D3#",
        "symbol" -> "D_3"
      |>,
      <|
        "centralizer" -> "n10",
        "class_size" -> 10,
        "covers" -> {"n02", "n04"},
        "id" -> "n10",
        "magnetic_type" -> "II",
        "node" -> "n02",
        "normal" -> False,
        "normalizer" -> "n17",
        "order" -> 6,
        "record" -> "magnetic/C3-1p#",
        "symbol" -> "C_31'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 10,
        "covers" -> {"n03", "n04"},
        "id" -> "n11",
        "magnetic_type" -> "III",
        "node" -> "n05",
        "normal" -> False,
        "normalizer" -> "n17",
        "order" -> 6,
        "record" -> "magnetic/D3-C3#",
        "symbol" -> "D_3(C_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n02"|>
      |>,
      <|
        "centralizer" -> "n12",
        "class_size" -> 5,
        "covers" -> {"n05", "n06", "n07"},
        "id" -> "n12",
        "magnetic_type" -> "II",
        "node" -> "n03",
        "normal" -> False,
        "normalizer" -> "n19",
        "order" -> 8,
        "record" -> "magnetic/D2-1p#",
        "symbol" -> "D_21'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 6,
        "covers" -> {"n01", "n08"},
        "id" -> "n13",
        "magnetic_type" -> "I",
        "node" -> "n06",
        "normal" -> False,
        "normalizer" -> "n18",
        "order" -> 10,
        "record" -> "rotation/D5#",
        "symbol" -> "D_5"
      |>,
      <|
        "centralizer" -> "n14",
        "class_size" -> 6,
        "covers" -> {"n02", "n08"},
        "id" -> "n14",
        "magnetic_type" -> "II",
        "node" -> "n04",
        "normal" -> False,
        "normalizer" -> "n18",
        "order" -> 10,
        "record" -> "magnetic/C5-1p#",
        "symbol" -> "C_51'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 6,
        "covers" -> {"n03", "n08"},
        "id" -> "n15",
        "magnetic_type" -> "III",
        "node" -> "n06",
        "normal" -> False,
        "normalizer" -> "n18",
        "order" -> 10,
        "record" -> "magnetic/D5-C5#",
        "symbol" -> "D_5(C_5)",
        "unitary" -> <|"member" -> 0, "node" -> "n04"|>
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 5,
        "covers" -> {"n04", "n05"},
        "id" -> "n16",
        "magnetic_type" -> "I",
        "node" -> "n07",
        "normal" -> False,
        "normalizer" -> "n19",
        "order" -> 12,
        "record" -> "rotation/T#",
        "symbol" -> "T"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 10,
        "covers" -> {"n06", "n09", "n10", "n11"},
        "id" -> "n17",
        "magnetic_type" -> "II",
        "node" -> "n05",
        "normal" -> False,
        "normalizer" -> "n17",
        "order" -> 12,
        "record" -> "magnetic/D3-1p#",
        "symbol" -> "D_31'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 6,
        "covers" -> {"n06", "n13", "n14", "n15"},
        "id" -> "n18",
        "magnetic_type" -> "II",
        "node" -> "n06",
        "normal" -> False,
        "normalizer" -> "n18",
        "order" -> 20,
        "record" -> "magnetic/D5-1p#",
        "symbol" -> "D_51'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 5,
        "covers" -> {"n10", "n12", "n16"},
        "id" -> "n19",
        "magnetic_type" -> "II",
        "node" -> "n07",
        "normal" -> False,
        "normalizer" -> "n19",
        "order" -> 24,
        "record" -> "magnetic/T-1p#",
        "symbol" -> "T1'"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 1,
        "covers" -> {"n09", "n13", "n16"},
        "id" -> "n20",
        "magnetic_type" -> "I",
        "node" -> "n08",
        "normal" -> True,
        "normalizer" -> "n21",
        "order" -> 60,
        "record" -> "rotation/I#",
        "symbol" -> "I"
      |>,
      <|
        "centralizer" -> "n02",
        "class_size" -> 1,
        "covers" -> {"n17", "n18", "n19", "n20"},
        "id" -> "n21",
        "magnetic_type" -> "II",
        "node" -> "n08",
        "normal" -> True,
        "normalizer" -> "n21",
        "order" -> 120,
        "record" -> "magnetic/I-1p#",
        "symbol" -> "I1'"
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
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 0, "2,2" -> 2, "3,1" -> 0|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 2, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 2, "3,1" -> 1|>,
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
        "polar_even" -> <|
          "denominator" -> {2, 6, 10},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar_odd" -> <|"denominator" -> {2, 6, 10}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 1, "1,3" -> 1, "2,1" -> 2, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "T1",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 4, "2,1" -> 1, "2,2" -> 6, "3,1" -> 4|>,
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
        "polar_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 1, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 2, "2,1" -> 2, "2,2" -> 8, "3,1" -> 2|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 6, "2,1" -> 3, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 6, "2,1" -> 3, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 2, "2,1" -> 3, "2,2" -> 8, "3,1" -> 2|>,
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
        "polar_even" -> <|"denominator" -> {2, 2, 3}, "numerator" -> {1, 0, 0, 0, 1}|>,
        "polar_odd" -> <|
          "denominator" -> {2, 2, 30},
          "numerator" -> {1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 4, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 4, "2,1" -> 4, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "H",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 1, "2,1" -> 1, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 2, "1,3" -> 4, "2,1" -> 2, "2,2" -> 6, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 1, "1,3" -> 1, "2,1" -> 2, "2,2" -> 6, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 5}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 4, 10}, "numerator" -> {1, 1, 1, 0, 0, 0, 1, 1, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 4, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 9, "2,1" -> 4, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 3, "1,3" -> 4, "2,1" -> 4, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 1, 1, 1, 1}|>
      |>
    |>
  }
|>;
