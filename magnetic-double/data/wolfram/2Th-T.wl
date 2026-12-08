(* 2Th-T (2T_h(T)): data/json/2Th-T.json as a Wolfram Language association. *)
(* Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2). *)
o3md = <|
  "antiunitary_classes" -> {
    <|
      "ambivalent" -> False,
      "class" -> "i",
      "element_order" -> 4,
      "inverse_class" -> "bi",
      "power_map" -> "bE"
    |>,
    <|
      "ambivalent" -> False,
      "class" -> "bi",
      "element_order" -> 4,
      "inverse_class" -> "i",
      "power_map" -> "bE"
    |>,
    <|
      "ambivalent" -> False,
      "class" -> "S6",
      "element_order" -> 12,
      "inverse_class" -> "bS65",
      "power_map" -> "C3"
    |>,
    <|
      "ambivalent" -> False,
      "class" -> "bS6",
      "element_order" -> 12,
      "inverse_class" -> "S65",
      "power_map" -> "C3"
    |>,
    <|
      "ambivalent" -> False,
      "class" -> "S65",
      "element_order" -> 12,
      "inverse_class" -> "bS6",
      "power_map" -> "C32"
    |>,
    <|
      "ambivalent" -> False,
      "class" -> "bS65",
      "element_order" -> 12,
      "inverse_class" -> "S6",
      "power_map" -> "C32"
    |>,
    <|
      "ambivalent" -> True,
      "class" -> "sh",
      "element_order" -> 2,
      "inverse_class" -> "sh",
      "power_map" -> "E"
    |>
  },
  "clebsch_gordan" -> <|
    "corepresentations" -> {"A", "1E", "T", "E1h", "1G3h"},
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "c" -> "E1h",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/0/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A",
        "b" -> "1G3h",
        "couplings" -> {
          <|
            "c" -> "1G3h",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/1/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "c" -> "1G3h",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/3/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E",
        "b" -> "1G3h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 4|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>,
              <|
                "mu" -> 2,
                "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 3|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "row order"
          |>,
          <|
            "N" -> 2,
            "c" -> "E1h",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 2, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 1, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 2, "k" -> 2|>
                }
              |>
            },
            "separation" -> "row order"
          |>,
          <|
            "N" -> 1,
            "c" -> "1G3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 4|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 3|>}|>,
              <|"mu" -> 3, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 4, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "c" -> "E1h",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "double/2T#/clebsch_gordan/products/9/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "1G3h",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/9/couplings/1",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T",
        "b" -> "1G3h",
        "couplings" -> {
          <|
            "N" -> 6,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 2, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 3, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 1|>,
                  <|"e" -> 1, "i" -> 1, "k" -> 4|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 2, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "row order"
          |>,
          <|
            "N" -> 6,
            "c" -> "E1h",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 3|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 3, "k" -> 1|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 3, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 1, "k" -> 4|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 3, "k" -> 2|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "row order"
          |>,
          <|
            "c" -> "1G3h",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/10/couplings/1",
            "separation" -> "row order"
          |>,
          <|
            "N" -> 3,
            "c" -> "1G3h",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 3|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> -1, "i" -> 1, "k" -> 4|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> -1, "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 2, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 4,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 2, "k" -> 2|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 1|>
                }
              |>
            },
            "separation" -> "row order"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "c" -> "A",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/12/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "double/2T#/clebsch_gordan/products/12/couplings/1",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "1G3h",
        "couplings" -> {
          <|
            "c" -> "1E",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "double/2T#/clebsch_gordan/products/13/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 1|>,
                  <|"e" -> 1, "i" -> 1, "k" -> 4|>,
                  <|"e" -> -1, "i" -> 2, "k" -> 2|>,
                  <|"e" -> 1, "i" -> 2, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 1, "k" -> 4|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 2, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 2|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 1|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 4|>
                }
              |>
            },
            "separation" -> "row order"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 1, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 4|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/12], "i" -> 1, "k" -> 2|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 1, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 2, "k" -> 1|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 4|>
                }
              |>
            },
            "separation" -> "row order"
          |>
        }
      |>,
      <|
        "a" -> "1G3h",
        "b" -> "1G3h",
        "couplings" -> {
          <|
            "N" -> 4,
            "c" -> "A",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 2, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 3, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 4, "k" -> 2|>
                }
              |>
            },
            "separation" -> "exchange-symmetric"
          |>,
          <|
            "N" -> 4,
            "c" -> "A",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 3|>,
                  <|"e" -> 1, "i" -> 2, "k" -> 4|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 1|>,
                  <|"e" -> -1, "i" -> 4, "k" -> 2|>
                }
              |>
            },
            "separation" -> "exchange-antisymmetric"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 3, "k" -> 4|>, <|"e" -> -1, "i" -> 4, "k" -> 3|>}
              |>,
              <|
                "mu" -> 2,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>, <|"e" -> -1, "i" -> 2, "k" -> 1|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1, "i" -> 2, "k" -> 2|>,
                  <|"e" -> 1, "i" -> 3, "k" -> 3|>,
                  <|"e" -> -1, "i" -> 4, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/12], "i" -> 1, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/12], "i" -> 2, "k" -> 2|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 3, "k" -> 3|>,
                  <|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 4, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 3, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 4, "k" -> 3|>
                }
              |>
            },
            "separation" -> "exchange-symmetric, row order"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 2,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 3, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 4, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 3, "k" -> 3|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 4, "k" -> 4|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 2, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 3, "k" -> 4|>,
                  <|"e" -> -1 Exp[2 Pi I/12], "i" -> 4, "k" -> 3|>
                }
              |>
            },
            "separation" -> "exchange-symmetric, row order"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 3,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 2, "k" -> 3|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 3, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 4, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 4|>,
                  <|"e" -> -1, "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 2|>,
                  <|"e" -> 1, "i" -> 4, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/4], "i" -> 1, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 3, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 4, "k" -> 2|>
                }
              |>
            },
            "separation" -> "exchange-symmetric, row order"
          |>,
          <|
            "N" -> 4,
            "c" -> "T",
            "kappa" -> 4,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 4|>,
                  <|"e" -> 1, "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 4, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 1, "k" -> 4|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 2, "k" -> 3|>,
                  <|"e" -> -1 Exp[2 Pi I/4], "i" -> 3, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/4], "i" -> 4, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {
                  <|"e" -> 1, "i" -> 1, "k" -> 3|>,
                  <|"e" -> -1, "i" -> 2, "k" -> 4|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 1|>,
                  <|"e" -> 1, "i" -> 4, "k" -> 2|>
                }
              |>
            },
            "separation" -> "exchange-antisymmetric"
          |>
        }
      |>
    }
  |>,
  "corepresentation_table" -> <|
    "characters" -> {{2, -2, 1, -1, 0}, {4, -4, -1, 1, 0}},
    "classes" -> {{"E"}, {"bE"}, {"C3", "C32"}, {"bC3", "bC32"}, {"C2"}},
    "rows" -> {{"E1h"}, {"1G3h", "2G3h"}}
  |>,
  "corepresentations" -> {
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{0, -1}, {1, 0}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "E1h"
    |>,
    <|"case" -> "c", "indicator" -> 0, "irrep" -> "1G3h", "partner" -> "2G3h"|>
  },
  "frame" -> "magnetic/Th-T#/frame",
  "fusion" -> <|
    "corepresentations" -> {"A", "1E", "T", "E1h", "1G3h"},
    "products" -> {
      <|
        "a" -> "A",
        "b" -> "E1h",
        "terms" -> {<|"corepresentation" -> "E1h", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A",
        "b" -> "1G3h",
        "terms" -> {<|"corepresentation" -> "1G3h", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "1E",
        "b" -> "E1h",
        "terms" -> {<|"corepresentation" -> "1G3h", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "1E",
        "b" -> "1G3h",
        "terms" -> {
          <|"corepresentation" -> "E1h", "multiplicity" -> 2|>,
          <|"corepresentation" -> "1G3h", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T",
        "b" -> "E1h",
        "terms" -> {
          <|"corepresentation" -> "E1h", "multiplicity" -> 1|>,
          <|"corepresentation" -> "1G3h", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T",
        "b" -> "1G3h",
        "terms" -> {
          <|"corepresentation" -> "E1h", "multiplicity" -> 2|>,
          <|"corepresentation" -> "1G3h", "multiplicity" -> 2|>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E1h",
        "terms" -> {
          <|"corepresentation" -> "A", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "1G3h",
        "terms" -> {
          <|"corepresentation" -> "1E", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T", "multiplicity" -> 2|>
        }
      |>,
      <|
        "a" -> "1G3h",
        "b" -> "1G3h",
        "terms" -> {
          <|"corepresentation" -> "A", "multiplicity" -> 2|>,
          <|"corepresentation" -> "1E", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T", "multiplicity" -> 4|>
        }
      |>
    }
  |>,
  "group" -> <|
    "G" -> "double/2Th#",
    "H" -> "double/2T#",
    "abstract_type" -> "((Z_4 x Z_2) : Z_2) : Z_3",
    "centralizer" -> <|"normalizer_index" -> 24, "symbol" -> "2C_i1'"|>,
    "cover_of" -> "magnetic/Th-T#",
    "gap_smallgroup_id" -> {48, 33},
    "hermann_mauguin" -> "^dm'-3'",
    "magnetic_type" -> "III",
    "node" -> "n16",
    "normalizer" -> <|"index" -> 4, "symbol" -> "2O_h1'"|>,
    "symbol" -> "2T_h(T)",
    "symmetry_number" -> "rotation/Th#/group/symmetry_number"
  |>,
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 6|>,
        <|"components" -> {<|"e" -> 1, "generator" -> 2|>}, "degree" -> 8|>,
        <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 12|>
      },
      "real_form" -> "non-split",
      "relation" -> <|
        "degree" -> 24,
        "terms" -> {
          <|"exponents" -> {0, 0, 2}, "value" -> 1|>,
          <|"exponents" -> {0, 3, 0}, "value" -> -1|>,
          <|"exponents" -> {4, 0, 0}, "value" -> 108|>
        }
      |>,
      "ring" -> "double/2T#/invariants/binary",
      "semi_invariants" -> {
        <|
          "case" -> "c",
          "irrep" -> "1E",
          "module" -> "double/2T#/invariants/binary/semi_invariants/0",
          "partner" -> "2E"
        |>,
        <|
          "case" -> "c",
          "irrep" -> "2E",
          "module" -> "double/2T#/invariants/binary/semi_invariants/1",
          "partner" -> "1E"
        |>
      }
    |>,
    "higher" -> {
      <|
        "case" -> "c",
        "corepresentation" -> "1G3h",
        "dim" -> 4,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 2|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 2|>}, "degree" -> 4|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 4|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 4|>}, "degree" -> 4|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 5|>}, "degree" -> 4|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 6|>}, "degree" -> 6|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 7|>}, "degree" -> 6|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 8|>}, "degree" -> 6|>
        },
        "members" -> {"1G3h", "2G3h"},
        "same_as" -> "magnetic-double/2T-1p#/invariants/higher/0/ring"
      |>
    },
    "molien" -> <|
      "irreps" -> "double/2T#/invariants/molien/irreps",
      "levels" -> {
        <|
          "case" -> "c",
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "hilbert_series" -> "double/2T#/invariants/molien/levels/0/hilbert_series",
          "members" -> {"1G3h", "2G3h"}
        |>
      }
    |>,
    "two_vectors" -> "magnetic/Th-T#/invariants/two_vectors",
    "vector_pairs" -> "magnetic/Th-T#/invariants/vector_pairs"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2Th-T.json.gz",
    "levels" -> {
      <|
        "case" -> "a",
        "dimension" -> 2,
        "kramers" -> True,
        "level" -> "E1h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 1|>,
            <|"irrep" -> "Tu", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {1},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {2}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 0, 2, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 1, 1, 2}|>,
          "magnetic" -> <|"count" -> {1, 1, 0, 2, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 1, 1, 2}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 1, 1, 2, 0, 2, 0, 1, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 1, 1, 2, 0, 2, 0, 1, 1}|>
        |>
      |>,
      <|
        "blocks" -> {"1G3h", "2G3h"},
        "case" -> "c",
        "dimension" -> 4,
        "kramers" -> True,
        "level" -> "1G3h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 1|>,
            <|"irrep" -> "1Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "Tg", "multiplicity" -> 1|>,
            <|"irrep" -> "Au", "multiplicity" -> 1|>,
            <|"irrep" -> "Tu", "multiplicity" -> 3|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 0, "odd" -> 0|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 9,
          "splits_first_order" -> <|
            "electric" -> {1, 2},
            "electric-toroidal" -> {0, 1, 2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {0, 1, 2}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 3, 3, 7, 5}|>,
          "electric-toroidal" -> <|"count" -> {1, 1, 3, 3, 7}|>,
          "magnetic" -> <|"count" -> {1, 3, 3, 7, 5}|>,
          "magnetic-toroidal" -> <|"count" -> {1, 1, 3, 3, 7}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 2, 2, 4, 2, 3, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 2, 2, 4, 2, 3, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "kramers" -> True,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 1|>,
            <|"irrep" -> "Tu", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> <|"even" -> 1, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {1},
            "electric-toroidal" -> {2},
            "magnetic" -> {1},
            "magnetic-toroidal" -> {2}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 1, 0, 2, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 1, 1, 2}|>,
          "magnetic" -> <|"count" -> {1, 1, 0, 2, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 1, 1, 2}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 1, 1, 2, 0, 2, 0, 1, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 1, 1, 2, 0, 2, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 4,
        "kramers" -> True,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 1|>,
            <|"irrep" -> "1Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "Tg", "multiplicity" -> 1|>,
            <|"irrep" -> "Au", "multiplicity" -> 1|>,
            <|"irrep" -> "Tu", "multiplicity" -> 3|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 0, "odd" -> 0|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 9,
          "splits_first_order" -> <|
            "electric" -> {1, 2},
            "electric-toroidal" -> {0, 1, 2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {0, 1, 2}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 3, 3, 7, 5}|>,
          "electric-toroidal" -> <|"count" -> {1, 1, 3, 3, 7}|>,
          "magnetic" -> <|"count" -> {1, 3, 3, 7, 5}|>,
          "magnetic-toroidal" -> <|"count" -> {1, 1, 3, 3, 7}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 2, 2, 4, 2, 3, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 6}, "numerator" -> {1, 1, 2, 2, 4, 2, 3, 1}|>
        |>
      |>
    }
  |>,
  "level_operators" -> {
    <|
      "corepresentation" -> "E1h",
      "terms" -> {
        <|"irrep" -> "Ag", "multiplicity" -> 1|>,
        <|"irrep" -> "Tu", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "1G3h",
      "terms" -> {
        <|"irrep" -> "Ag", "multiplicity" -> 1|>,
        <|"irrep" -> "1Eg", "multiplicity" -> 1|>,
        <|"irrep" -> "Tg", "multiplicity" -> 1|>,
        <|"irrep" -> "Au", "multiplicity" -> 1|>,
        <|"irrep" -> "Tu", "multiplicity" -> 3|>
      }
    |>
  },
  "monomorphism" -> <|
    "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}
  |>,
  "representative" -> 24,
  "schema" -> "point-group-atlas/magnetic-double/group/1",
  "signs" -> {
    <|"class" -> "E", "elements" -> {0}, "sign" -> 1|>,
    <|"class" -> "bE", "elements" -> {1}, "sign" -> 1|>,
    <|"class" -> "C3", "elements" -> {2, 4, 6, 8}, "sign" -> 1|>,
    <|"class" -> "bC3", "elements" -> {3, 5, 7, 9}, "sign" -> 1|>,
    <|"class" -> "C32", "elements" -> {10, 12, 14, 16}, "sign" -> 1|>,
    <|"class" -> "bC32", "elements" -> {11, 13, 15, 17}, "sign" -> 1|>,
    <|"class" -> "C2", "elements" -> {18, 19, 20, 21, 22, 23}, "sign" -> 1|>,
    <|"class" -> "i", "elements" -> {24}, "sign" -> -1|>,
    <|"class" -> "bi", "elements" -> {25}, "sign" -> -1|>,
    <|"class" -> "S6", "elements" -> {26, 28, 30, 32}, "sign" -> -1|>,
    <|"class" -> "bS6", "elements" -> {27, 29, 31, 33}, "sign" -> -1|>,
    <|"class" -> "S65", "elements" -> {34, 36, 38, 40}, "sign" -> -1|>,
    <|"class" -> "bS65", "elements" -> {35, 37, 39, 41}, "sign" -> -1|>,
    <|"class" -> "sh", "elements" -> {42, 43, 44, 45, 46, 47}, "sign" -> -1|>
  },
  "spin_orbitals" -> <|
    "form" -> "LS",
    "from" -> "double/2Th#/spin_orbitals",
    "shells" -> {
      <|
        "functions" -> {"s"},
        "l" -> 0,
        "levels" -> {
          <|
            "copies" -> {
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"e" -> 1, "function" -> "s", "twoMs" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"e" -> 1, "function" -> "s", "twoMs" -> -1|>}, "mu" -> 2|>
                }
              |>
            },
            "orbital_id" -> "Ag"
          |>
        },
        "shell" -> "s"
      |>,
      <|
        "functions" -> {"p_x", "p_y", "p_z"},
        "l" -> 1,
        "levels" -> {
          <|
            "copies" -> {
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hu", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"e" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> -1|>,
                      <|"e" -> 1, "function" -> "p_z", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> 1|>,
                      <|"e" -> -1, "function" -> "p_z", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "corepresentation" -> "1G3h",
                "dim" -> 4,
                "from" -> <|"irrep" -> "1G3hu", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "p_y", "twoMs" -> -1|>,
                      <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "function" -> "p_z", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"e" -> Exp[2 Pi I/12], "function" -> "p_y", "twoMs" -> 1|>,
                      <|"e" -> (1 + Exp[2 Pi I/3]), "function" -> "p_z", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "function" -> "p_y", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/3], "function" -> "p_z", "twoMs" -> -1|>
                    },
                    "mu" -> 3
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "function" -> "p_y", "twoMs" -> -1|>,
                      <|"e" -> -1 Exp[2 Pi I/3], "function" -> "p_z", "twoMs" -> 1|>
                    },
                    "mu" -> 4
                  |>
                }
              |>
            },
            "orbital_id" -> "Tu"
          |>
        },
        "shell" -> "p"
      |>,
      <|
        "functions" -> {"d_z2", "d_x2-y2", "d_xy", "d_yz", "d_zx"},
        "l" -> 2,
        "levels" -> {
          <|
            "copies" -> {
              <|
                "corepresentation" -> "1G3h",
                "dim" -> 4,
                "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_z2", "twoMs" -> 1|>,
                      <|"e" -> (1 + 2 Exp[2 Pi I/3]), "function" -> "d_x2-y2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_z2", "twoMs" -> -1|>,
                      <|"e" -> (1 + 2 Exp[2 Pi I/3]), "function" -> "d_x2-y2", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_z2", "twoMs" -> -1|>,
                      <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "function" -> "d_x2-y2", "twoMs" -> -1|>
                    },
                    "mu" -> 3
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -1, "function" -> "d_z2", "twoMs" -> 1|>,
                      <|"e" -> (1 + 2 Exp[2 Pi I/3]), "function" -> "d_x2-y2", "twoMs" -> 1|>
                    },
                    "mu" -> 4
                  |>
                }
              |>
            },
            "orbital_id" -> "1Eg",
            "partner" -> "2Eg"
          |>,
          <|
            "copies" -> {
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> 1|>,
                      <|"e" -> Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"e" -> -1, "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -1 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> -1|>,
                      <|"e" -> Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"e" -> 1, "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "corepresentation" -> "1G3h",
                "dim" -> 4,
                "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_xy", "twoMs" -> 1|>,
                      <|"e" -> Exp[2 Pi I/3], "function" -> "d_yz", "twoMs" -> -1|>,
                      <|
                        "e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
                        "function" -> "d_zx",
                        "twoMs" -> -1
                      |>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -1, "function" -> "d_xy", "twoMs" -> -1|>,
                      <|"e" -> Exp[2 Pi I/3], "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_xy", "twoMs" -> -1|>,
                      <|"e" -> (1 + Exp[2 Pi I/3]), "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 3
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 1, "function" -> "d_xy", "twoMs" -> 1|>,
                      <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 4
                  |>
                }
              |>
            },
            "orbital_id" -> "Tg"
          |>
        },
        "shell" -> "d"
      |>,
      <|
        "functions" -> {"f_z3", "f_xz2", "f_yz2", "f_z(x2-y2)", "f_xyz", "f_x(x2-3y2)", "f_y(3x2-y2)"},
        "l" -> 3,
        "levels" -> {
          <|
            "copies" -> {
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hu", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"e" -> Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"e" -> Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> -1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "orbital_id" -> "Au"
          |>,
          <|
            "copies" -> {
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hu", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 2, "function" -> "f_z3", "twoMs" -> 1|>,
                      <|"e" -> -3 Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>,
                      <|"e" -> -6, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"e" -> 4, "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -2, "function" -> "f_z3", "twoMs" -> -1|>,
                      <|"e" -> 3 Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>,
                      <|"e" -> 6, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"e" -> 4, "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"e" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "corepresentation" -> "E1h",
                "dim" -> 2,
                "from" -> <|"irrep" -> "E1hu", "kappa" -> 2|>,
                "kappa" -> 2,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 2, "function" -> "f_z3", "twoMs" -> 1|>,
                      <|"e" -> -4, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"e" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>,
                      <|"e" -> 10, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"e" -> -5 Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -2, "function" -> "f_z3", "twoMs" -> -1|>,
                      <|"e" -> -4, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>,
                      <|"e" -> -10, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"e" -> 5 Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "corepresentation" -> "1G3h",
                "dim" -> 4,
                "from" -> <|"irrep" -> "1G3hu", "kappa" -> 1|>,
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> 2, "function" -> "f_z3", "twoMs" -> 1|>,
                      <|
                        "e" -> (-3 Exp[2 Pi I/12] + 3 Exp[2 Pi I 3/12]),
                        "function" -> "f_yz2",
                        "twoMs" -> -1
                      |>,
                      <|"e" -> -6, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"e" -> 4 Exp[2 Pi I/3], "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|
                        "e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
                        "function" -> "f_y(3x2-y2)",
                        "twoMs" -> -1
                      |>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -2, "function" -> "f_z3", "twoMs" -> -1|>,
                      <|
                        "e" -> (3 Exp[2 Pi I/12] + -3 Exp[2 Pi I 3/12]),
                        "function" -> "f_yz2",
                        "twoMs" -> 1
                      |>,
                      <|"e" -> 6, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"e" -> 4 Exp[2 Pi I/3], "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|
                        "e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
                        "function" -> "f_y(3x2-y2)",
                        "twoMs" -> 1
                      |>
                    },
                    "mu" -> 2
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -2, "function" -> "f_z3", "twoMs" -> -1|>,
                      <|"e" -> -3 Exp[2 Pi I/12], "function" -> "f_yz2", "twoMs" -> 1|>,
                      <|"e" -> 6, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"e" -> (-4 + -4 Exp[2 Pi I/3]), "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 3
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> -2, "function" -> "f_z3", "twoMs" -> 1|>,
                      <|"e" -> -3 Exp[2 Pi I/12], "function" -> "f_yz2", "twoMs" -> -1|>,
                      <|"e" -> 6, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"e" -> (4 + 4 Exp[2 Pi I/3]), "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 4
                  |>
                }
              |>,
              <|
                "corepresentation" -> "1G3h",
                "dim" -> 4,
                "from" -> <|"irrep" -> "1G3hu", "kappa" -> 2|>,
                "kappa" -> 2,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"e" -> (2 + 2 Exp[2 Pi I/3]), "function" -> "f_z3", "twoMs" -> 1|>,
                      <|"e" -> 4, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"e" -> Exp[2 Pi I/12], "function" -> "f_yz2", "twoMs" -> -1|>,
                      <|"e" -> (10 + 10 Exp[2 Pi I/3]), "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"e" -> -5 Exp[2 Pi I/12], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> (-2 + -2 Exp[2 Pi I/3]), "function" -> "f_z3", "twoMs" -> -1|>,
                      <|"e" -> 4, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"e" -> -1 Exp[2 Pi I/12], "function" -> "f_yz2", "twoMs" -> 1|>,
                      <|"e" -> (-10 + -10 Exp[2 Pi I/3]), "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"e" -> 5 Exp[2 Pi I/12], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 2 Exp[2 Pi I/3], "function" -> "f_z3", "twoMs" -> -1|>,
                      <|"e" -> 4, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|
                        "e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
                        "function" -> "f_yz2",
                        "twoMs" -> 1
                      |>,
                      <|"e" -> 10 Exp[2 Pi I/3], "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|
                        "e" -> (-5 Exp[2 Pi I/12] + 5 Exp[2 Pi I 3/12]),
                        "function" -> "f_y(3x2-y2)",
                        "twoMs" -> 1
                      |>
                    },
                    "mu" -> 3
                  |>,
                  <|
                    "components" -> {
                      <|"e" -> 2 Exp[2 Pi I/3], "function" -> "f_z3", "twoMs" -> 1|>,
                      <|"e" -> -4, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|
                        "e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
                        "function" -> "f_yz2",
                        "twoMs" -> -1
                      |>,
                      <|"e" -> 10 Exp[2 Pi I/3], "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|
                        "e" -> (-5 Exp[2 Pi I/12] + 5 Exp[2 Pi I 3/12]),
                        "function" -> "f_y(3x2-y2)",
                        "twoMs" -> -1
                      |>
                    },
                    "mu" -> 4
                  |>
                }
              |>
            },
            "orbital_id" -> "Tu"
          |>
        },
        "shell" -> "f"
      |>
    }
  |>,
  "splitting" -> {
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "E1h",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>
          }
        |>
      },
      "irrep" -> "E1hg",
      "terms" -> {<|"corepresentation" -> "E1h", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "1G3h",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> 1, "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> 1, "i" -> 4|>}|>
          }
        |>
      },
      "irrep" -> "1G3hg",
      "terms" -> {<|"corepresentation" -> "1G3h", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "E1h",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
          }
        |>
      },
      "irrep" -> "E1hu",
      "terms" -> {<|"corepresentation" -> "E1h", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "1G3h",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> -1, "i" -> 3|>}|>,
            <|"mu" -> 4, "terms" -> {<|"e" -> -1, "i" -> 4|>}|>
          }
        |>
      },
      "irrep" -> "1G3hu",
      "terms" -> {<|"corepresentation" -> "1G3h", "multiplicity" -> 1|>}
    |>
  },
  "subduction_basis" -> <|
    "enumerated" -> <|
      "block_count" -> 44,
      "blocks" -> {
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 3,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -3|>, <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 1|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {<|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -1|>, <|"e" -> -1, "twoM" -> 3|>},
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> -1|>, <|"e" -> -1, "twoM" -> 3|>},
              "mu" -> 3
            |>,
            <|
              "components" -> {<|"e" -> -1, "twoM" -> -3|>, <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 1|>},
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 5,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 5, "twoM" -> -3|>, <|"e" -> -1, "twoM" -> 5|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {<|"e" -> -1, "twoM" -> -5|>, <|"e" -> 5, "twoM" -> 3|>},
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 5,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -3|>,
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 1, "twoM" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -5|>,
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 1, "twoM" -> 3|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -5|>,
                <|"e" -> (2 + 4 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 1, "twoM" -> 3|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -3|>,
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -1, "twoM" -> 5|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 7,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -7|>, <|"e" -> 7, "twoM" -> 1|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {<|"e" -> -7, "twoM" -> -1|>, <|"e" -> -1, "twoM" -> 7|>},
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 7,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -3|>, <|"e" -> -1, "twoM" -> 5|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -5|>, <|"e" -> -1, "twoM" -> 3|>},
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 7,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -7|>,
                <|"e" -> (3 + 6 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -5, "twoM" -> 1|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 5, "twoM" -> -1|>,
                <|"e" -> (-3 + -6 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 5, "twoM" -> -1|>,
                <|"e" -> (3 + 6 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 7|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -7|>,
                <|"e" -> (3 + 6 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 5, "twoM" -> 1|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> 5|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 9,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -7|>, <|"e" -> 14, "twoM" -> 1|>, <|"e" -> 1, "twoM" -> 9|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -9|>,
                <|"e" -> 14, "twoM" -> -1|>,
                <|"e" -> 1, "twoM" -> 7|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 9,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "twoM" -> -7|>,
                <|"e" -> -14, "twoM" -> 1|>,
                <|"e" -> (8 + 16 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 1, "twoM" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -9|>,
                <|"e" -> (8 + 16 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -14, "twoM" -> -1|>,
                <|"e" -> 5, "twoM" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -9|>,
                <|"e" -> (-8 + -16 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -14, "twoM" -> -1|>,
                <|"e" -> 5, "twoM" -> 7|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -5, "twoM" -> -7|>,
                <|"e" -> 14, "twoM" -> 1|>,
                <|"e" -> (8 + 16 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -1, "twoM" -> 9|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 9,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 3 Exp[2 Pi I/4], "twoM" -> -7|>,
                <|"e" -> (16 Exp[2 Pi I/12] + -8 Exp[2 Pi I 3/12]), "twoM" -> -3|>,
                <|"e" -> 6 Exp[2 Pi I/4], "twoM" -> 1|>,
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -9|>,
                <|"e" -> 6 Exp[2 Pi I/4], "twoM" -> -1|>,
                <|"e" -> (16 Exp[2 Pi I/12] + -8 Exp[2 Pi I 3/12]), "twoM" -> 3|>,
                <|"e" -> 3 Exp[2 Pi I/4], "twoM" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "twoM" -> -9|>,
                <|"e" -> -6 Exp[2 Pi I/4], "twoM" -> -1|>,
                <|"e" -> (16 Exp[2 Pi I/12] + -8 Exp[2 Pi I 3/12]), "twoM" -> 3|>,
                <|"e" -> -3 Exp[2 Pi I/4], "twoM" -> 7|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> 3 Exp[2 Pi I/4], "twoM" -> -7|>,
                <|"e" -> (-16 Exp[2 Pi I/12] + 8 Exp[2 Pi I 3/12]), "twoM" -> -3|>,
                <|"e" -> 6 Exp[2 Pi I/4], "twoM" -> 1|>,
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 9|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -11|>,
                <|"e" -> -22, "twoM" -> -3|>,
                <|"e" -> -11, "twoM" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 11, "twoM" -> -5|>,
                <|"e" -> 22, "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 11|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 5, "twoM" -> -7|>, <|"e" -> -6, "twoM" -> 1|>, <|"e" -> 1, "twoM" -> 9|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -9|>,
                <|"e" -> 6, "twoM" -> -1|>,
                <|"e" -> -5, "twoM" -> 7|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -11|>,
                <|"e" -> 20, "twoM" -> -3|>,
                <|"e" -> (-14 + -28 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -5, "twoM" -> 5|>,
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (2 + 4 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 5, "twoM" -> -5|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -20, "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 11|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 5, "twoM" -> -5|>,
                <|"e" -> (-14 + -28 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -20, "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 11|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -11|>,
                <|"e" -> -20, "twoM" -> -3|>,
                <|"e" -> (-14 + -28 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 5, "twoM" -> 5|>,
                <|"e" -> (-2 + -4 Exp[2 Pi I/3]), "twoM" -> 9|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> 13, "twoM" -> -7|>,
                <|"e" -> (-6 + -12 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 42, "twoM" -> 1|>,
                <|"e" -> (21 + 42 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -7, "twoM" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 7, "twoM" -> -9|>,
                <|"e" -> (-21 + -42 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -42, "twoM" -> -1|>,
                <|"e" -> (6 + 12 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -13, "twoM" -> 7|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 11|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 7, "twoM" -> -9|>,
                <|"e" -> (21 + 42 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -42, "twoM" -> -1|>,
                <|"e" -> (-6 + -12 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -13, "twoM" -> 7|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> 11|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> -13, "twoM" -> -7|>,
                <|"e" -> (-6 + -12 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -42, "twoM" -> 1|>,
                <|"e" -> (21 + 42 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 7, "twoM" -> 9|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 13, "twoM" -> -11|>,
                <|"e" -> -143, "twoM" -> 5|>,
                <|"e" -> 2, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 2, "twoM" -> -13|>,
                <|"e" -> -143, "twoM" -> -5|>,
                <|"e" -> 13, "twoM" -> 11|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> -7|>, <|"e" -> -2, "twoM" -> 1|>, <|"e" -> 1, "twoM" -> 9|>},
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -9|>,
                <|"e" -> -2, "twoM" -> -1|>,
                <|"e" -> 1, "twoM" -> 7|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 3, "twoM" -> -11|>,
                <|"e" -> 57, "twoM" -> -3|>,
                <|"e" -> 5, "twoM" -> 5|>,
                <|"e" -> -1, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -13|>,
                <|"e" -> 5, "twoM" -> -5|>,
                <|"e" -> 57, "twoM" -> 3|>,
                <|"e" -> 3, "twoM" -> 11|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "twoM" -> -11|>,
                <|"e" -> 33, "twoM" -> -3|>,
                <|"e" -> (-88 + -176 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 55, "twoM" -> 5|>,
                <|"e" -> (-8 + -16 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 3, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 3, "twoM" -> -13|>,
                <|"e" -> (-8 + -16 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 55, "twoM" -> -5|>,
                <|"e" -> (-88 + -176 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 33, "twoM" -> 3|>,
                <|"e" -> 5, "twoM" -> 11|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 3, "twoM" -> -13|>,
                <|"e" -> (8 + 16 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 55, "twoM" -> -5|>,
                <|"e" -> (88 + 176 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 33, "twoM" -> 3|>,
                <|"e" -> 5, "twoM" -> 11|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -5, "twoM" -> -11|>,
                <|"e" -> -33, "twoM" -> -3|>,
                <|"e" -> (-88 + -176 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -55, "twoM" -> 5|>,
                <|"e" -> (-8 + -16 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -3, "twoM" -> 13|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 7 Exp[2 Pi I/4], "twoM" -> -11|>,
                <|"e" -> (-52 Exp[2 Pi I/12] + 26 Exp[2 Pi I 3/12]), "twoM" -> -7|>,
                <|"e" -> -63 Exp[2 Pi I/4], "twoM" -> -3|>,
                <|"e" -> (-24 Exp[2 Pi I/12] + 12 Exp[2 Pi I 3/12]), "twoM" -> 1|>,
                <|"e" -> 25 Exp[2 Pi I/4], "twoM" -> 5|>,
                <|"e" -> (12 Exp[2 Pi I/12] + -6 Exp[2 Pi I 3/12]), "twoM" -> 9|>,
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -13|>,
                <|"e" -> (12 Exp[2 Pi I/12] + -6 Exp[2 Pi I 3/12]), "twoM" -> -9|>,
                <|"e" -> 25 Exp[2 Pi I/4], "twoM" -> -5|>,
                <|"e" -> (-24 Exp[2 Pi I/12] + 12 Exp[2 Pi I 3/12]), "twoM" -> -1|>,
                <|"e" -> -63 Exp[2 Pi I/4], "twoM" -> 3|>,
                <|"e" -> (-52 Exp[2 Pi I/12] + 26 Exp[2 Pi I 3/12]), "twoM" -> 7|>,
                <|"e" -> 7 Exp[2 Pi I/4], "twoM" -> 11|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "twoM" -> -13|>,
                <|"e" -> (12 Exp[2 Pi I/12] + -6 Exp[2 Pi I 3/12]), "twoM" -> -9|>,
                <|"e" -> -25 Exp[2 Pi I/4], "twoM" -> -5|>,
                <|"e" -> (-24 Exp[2 Pi I/12] + 12 Exp[2 Pi I 3/12]), "twoM" -> -1|>,
                <|"e" -> 63 Exp[2 Pi I/4], "twoM" -> 3|>,
                <|"e" -> (-52 Exp[2 Pi I/12] + 26 Exp[2 Pi I 3/12]), "twoM" -> 7|>,
                <|"e" -> -7 Exp[2 Pi I/4], "twoM" -> 11|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> 7 Exp[2 Pi I/4], "twoM" -> -11|>,
                <|"e" -> (52 Exp[2 Pi I/12] + -26 Exp[2 Pi I 3/12]), "twoM" -> -7|>,
                <|"e" -> -63 Exp[2 Pi I/4], "twoM" -> -3|>,
                <|"e" -> (24 Exp[2 Pi I/12] + -12 Exp[2 Pi I 3/12]), "twoM" -> 1|>,
                <|"e" -> 25 Exp[2 Pi I/4], "twoM" -> 5|>,
                <|"e" -> (-12 Exp[2 Pi I/12] + 6 Exp[2 Pi I 3/12]), "twoM" -> 9|>,
                <|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 13|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -15|>,
                <|"e" -> 21, "twoM" -> -7|>,
                <|"e" -> 99, "twoM" -> 1|>,
                <|"e" -> 7, "twoM" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -7, "twoM" -> -9|>,
                <|"e" -> -99, "twoM" -> -1|>,
                <|"e" -> -21, "twoM" -> 7|>,
                <|"e" -> -1, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -11|>,
                <|"e" -> 13, "twoM" -> -3|>,
                <|"e" -> -13, "twoM" -> 5|>,
                <|"e" -> -1, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -13|>,
                <|"e" -> 13, "twoM" -> -5|>,
                <|"e" -> -13, "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 11|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -15|>,
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -51, "twoM" -> 1|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -14, "twoM" -> 9|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 14, "twoM" -> -9|>,
                <|"e" -> (-14 + -28 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 51, "twoM" -> -1|>,
                <|"e" -> (-49 + -98 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 14, "twoM" -> -9|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 51, "twoM" -> -1|>,
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -15|>,
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 51, "twoM" -> 1|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 14, "twoM" -> 9|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> 13|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> -2460, "twoM" -> -11|>,
                <|"e" -> 2145, "twoM" -> -3|>,
                <|"e" -> (-6435 + -12870 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -9438, "twoM" -> 5|>,
                <|"e" -> (3250 + 6500 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 345, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -345, "twoM" -> -13|>,
                <|"e" -> (-3250 + -6500 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 9438, "twoM" -> -5|>,
                <|"e" -> (6435 + 12870 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -2145, "twoM" -> 3|>,
                <|"e" -> 2460, "twoM" -> 11|>,
                <|"e" -> (-49 + -98 Exp[2 Pi I/3]), "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -345, "twoM" -> -13|>,
                <|"e" -> (3250 + 6500 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 9438, "twoM" -> -5|>,
                <|"e" -> (-6435 + -12870 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -2145, "twoM" -> 3|>,
                <|"e" -> 2460, "twoM" -> 11|>,
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (49 + 98 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> 2460, "twoM" -> -11|>,
                <|"e" -> -2145, "twoM" -> -3|>,
                <|"e" -> (-6435 + -12870 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 9438, "twoM" -> 5|>,
                <|"e" -> (3250 + 6500 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -345, "twoM" -> 13|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -15|>,
                <|"e" -> (-17 + -34 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> -171, "twoM" -> -7|>,
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 99, "twoM" -> 1|>,
                <|"e" -> (77 + 154 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 7, "twoM" -> 9|>,
                <|"e" -> (-7 + -14 Exp[2 Pi I/3]), "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (7 + 14 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -7, "twoM" -> -9|>,
                <|"e" -> (-77 + -154 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -99, "twoM" -> -1|>,
                <|"e" -> (-11 + -22 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 171, "twoM" -> 7|>,
                <|"e" -> (17 + 34 Exp[2 Pi I/3]), "twoM" -> 11|>,
                <|"e" -> -1, "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (-7 + -14 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -7, "twoM" -> -9|>,
                <|"e" -> (77 + 154 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -99, "twoM" -> -1|>,
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 171, "twoM" -> 7|>,
                <|"e" -> (-17 + -34 Exp[2 Pi I/3]), "twoM" -> 11|>,
                <|"e" -> -1, "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -15|>,
                <|"e" -> (-17 + -34 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> 171, "twoM" -> -7|>,
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -99, "twoM" -> 1|>,
                <|"e" -> (77 + 154 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -7, "twoM" -> 9|>,
                <|"e" -> (-7 + -14 Exp[2 Pi I/3]), "twoM" -> 13|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 51, "twoM" -> -15|>,
                <|"e" -> 4862, "twoM" -> 1|>,
                <|"e" -> 952, "twoM" -> 9|>,
                <|"e" -> 23, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 23, "twoM" -> -17|>,
                <|"e" -> 952, "twoM" -> -9|>,
                <|"e" -> 4862, "twoM" -> -1|>,
                <|"e" -> 51, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "twoM" -> -11|>,
                <|"e" -> -11, "twoM" -> -3|>,
                <|"e" -> 7, "twoM" -> 5|>,
                <|"e" -> -1, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -13|>,
                <|"e" -> 7, "twoM" -> -5|>,
                <|"e" -> -11, "twoM" -> 3|>,
                <|"e" -> 5, "twoM" -> 11|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 7, "twoM" -> -15|>,
                <|"e" -> -212, "twoM" -> -7|>,
                <|"e" -> -110, "twoM" -> 1|>,
                <|"e" -> 60, "twoM" -> 9|>,
                <|"e" -> -1, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -17|>,
                <|"e" -> 60, "twoM" -> -9|>,
                <|"e" -> -110, "twoM" -> -1|>,
                <|"e" -> -212, "twoM" -> 7|>,
                <|"e" -> 7, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 39, "twoM" -> -15|>,
                <|"e" -> (936 + 1872 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -2210, "twoM" -> 1|>,
                <|"e" -> (1456 + 2912 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -280, "twoM" -> 9|>,
                <|"e" -> (40 + 80 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> 19, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 19, "twoM" -> -17|>,
                <|"e" -> (40 + 80 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -280, "twoM" -> -9|>,
                <|"e" -> (1456 + 2912 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -2210, "twoM" -> -1|>,
                <|"e" -> (936 + 1872 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 39, "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 19, "twoM" -> -17|>,
                <|"e" -> (-40 + -80 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -280, "twoM" -> -9|>,
                <|"e" -> (-1456 + -2912 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -2210, "twoM" -> -1|>,
                <|"e" -> (-936 + -1872 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 39, "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -39, "twoM" -> -15|>,
                <|"e" -> (936 + 1872 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 2210, "twoM" -> 1|>,
                <|"e" -> (1456 + 2912 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 280, "twoM" -> 9|>,
                <|"e" -> (40 + 80 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> -19, "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> 124, "twoM" -> -11|>,
                <|"e" -> 572, "twoM" -> -3|>,
                <|"e" -> (286 + 572 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -364, "twoM" -> 5|>,
                <|"e" -> (-168 + -336 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 52, "twoM" -> 13|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> 52, "twoM" -> -13|>,
                <|"e" -> (-168 + -336 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> -364, "twoM" -> -5|>,
                <|"e" -> (286 + 572 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 572, "twoM" -> 3|>,
                <|"e" -> 124, "twoM" -> 11|>,
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> 52, "twoM" -> -13|>,
                <|"e" -> (168 + 336 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> -364, "twoM" -> -5|>,
                <|"e" -> (-286 + -572 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 572, "twoM" -> 3|>,
                <|"e" -> 124, "twoM" -> 11|>,
                <|"e" -> (-11 + -22 Exp[2 Pi I/3]), "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> -124, "twoM" -> -11|>,
                <|"e" -> -572, "twoM" -> -3|>,
                <|"e" -> (286 + 572 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 364, "twoM" -> 5|>,
                <|"e" -> (-168 + -336 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -52, "twoM" -> 13|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 7, "twoM" -> -15|>,
                <|"e" -> 172, "twoM" -> -7|>,
                <|"e" -> (-176 + -352 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -110, "twoM" -> 1|>,
                <|"e" -> (32 + 64 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 60, "twoM" -> 9|>,
                <|"e" -> (16 + 32 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> -1, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -17|>,
                <|"e" -> (16 + 32 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 60, "twoM" -> -9|>,
                <|"e" -> (32 + 64 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -110, "twoM" -> -1|>,
                <|"e" -> (-176 + -352 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 172, "twoM" -> 7|>,
                <|"e" -> 7, "twoM" -> 15|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -17|>,
                <|"e" -> (-16 + -32 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 60, "twoM" -> -9|>,
                <|"e" -> (-32 + -64 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -110, "twoM" -> -1|>,
                <|"e" -> (176 + 352 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 172, "twoM" -> 7|>,
                <|"e" -> 7, "twoM" -> 15|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -7, "twoM" -> -15|>,
                <|"e" -> -172, "twoM" -> -7|>,
                <|"e" -> (-176 + -352 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 110, "twoM" -> 1|>,
                <|"e" -> (32 + 64 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -60, "twoM" -> 9|>,
                <|"e" -> (16 + 32 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> 1, "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -19|>,
                <|"e" -> -342, "twoM" -> -3|>,
                <|"e" -> -152, "twoM" -> 5|>,
                <|"e" -> -19, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 19, "twoM" -> -13|>,
                <|"e" -> 152, "twoM" -> -5|>,
                <|"e" -> 342, "twoM" -> 3|>,
                <|"e" -> -1, "twoM" -> 19|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 39, "twoM" -> -15|>,
                <|"e" -> -442, "twoM" -> 1|>,
                <|"e" -> 408, "twoM" -> 9|>,
                <|"e" -> -5, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 5, "twoM" -> -17|>,
                <|"e" -> -408, "twoM" -> -9|>,
                <|"e" -> 442, "twoM" -> -1|>,
                <|"e" -> -39, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -19|>,
                <|"e" -> -140, "twoM" -> -11|>,
                <|"e" -> 78, "twoM" -> -3|>,
                <|"e" -> -572, "twoM" -> 5|>,
                <|"e" -> 121, "twoM" -> 13|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -121, "twoM" -> -13|>,
                <|"e" -> 572, "twoM" -> -5|>,
                <|"e" -> -78, "twoM" -> 3|>,
                <|"e" -> 140, "twoM" -> 11|>,
                <|"e" -> -1, "twoM" -> 19|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 4|>,
          "kappa" -> 4,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 15, "twoM" -> -15|>,
                <|"e" -> 348, "twoM" -> -7|>,
                <|"e" -> -286, "twoM" -> 1|>,
                <|"e" -> -84, "twoM" -> 9|>,
                <|"e" -> 7, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -7, "twoM" -> -17|>,
                <|"e" -> 84, "twoM" -> -9|>,
                <|"e" -> 286, "twoM" -> -1|>,
                <|"e" -> -348, "twoM" -> 7|>,
                <|"e" -> -15, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (10 Exp[2 Pi I/12] + -5 Exp[2 Pi I 3/12]), "twoM" -> -19|>,
                <|"e" -> -924 Exp[2 Pi I/4], "twoM" -> -7|>,
                <|"e" -> (1332 Exp[2 Pi I/12] + -666 Exp[2 Pi I 3/12]), "twoM" -> -3|>,
                <|"e" -> -2596 Exp[2 Pi I/4], "twoM" -> 1|>,
                <|"e" -> (1200 Exp[2 Pi I/12] + -600 Exp[2 Pi I 3/12]), "twoM" -> 5|>,
                <|"e" -> -324 Exp[2 Pi I/4], "twoM" -> 9|>,
                <|"e" -> (18 Exp[2 Pi I/12] + -9 Exp[2 Pi I 3/12]), "twoM" -> 13|>,
                <|"e" -> 4 Exp[2 Pi I/4], "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -4 Exp[2 Pi I/4], "twoM" -> -17|>,
                <|"e" -> (-18 Exp[2 Pi I/12] + 9 Exp[2 Pi I 3/12]), "twoM" -> -13|>,
                <|"e" -> 324 Exp[2 Pi I/4], "twoM" -> -9|>,
                <|"e" -> (-1200 Exp[2 Pi I/12] + 600 Exp[2 Pi I 3/12]), "twoM" -> -5|>,
                <|"e" -> 2596 Exp[2 Pi I/4], "twoM" -> -1|>,
                <|"e" -> (-1332 Exp[2 Pi I/12] + 666 Exp[2 Pi I 3/12]), "twoM" -> 3|>,
                <|"e" -> 924 Exp[2 Pi I/4], "twoM" -> 7|>,
                <|"e" -> (-10 Exp[2 Pi I/12] + 5 Exp[2 Pi I 3/12]), "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 4 Exp[2 Pi I/4], "twoM" -> -17|>,
                <|"e" -> (-18 Exp[2 Pi I/12] + 9 Exp[2 Pi I 3/12]), "twoM" -> -13|>,
                <|"e" -> -324 Exp[2 Pi I/4], "twoM" -> -9|>,
                <|"e" -> (-1200 Exp[2 Pi I/12] + 600 Exp[2 Pi I 3/12]), "twoM" -> -5|>,
                <|"e" -> -2596 Exp[2 Pi I/4], "twoM" -> -1|>,
                <|"e" -> (-1332 Exp[2 Pi I/12] + 666 Exp[2 Pi I 3/12]), "twoM" -> 3|>,
                <|"e" -> -924 Exp[2 Pi I/4], "twoM" -> 7|>,
                <|"e" -> (-10 Exp[2 Pi I/12] + 5 Exp[2 Pi I 3/12]), "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (-10 Exp[2 Pi I/12] + 5 Exp[2 Pi I 3/12]), "twoM" -> -19|>,
                <|"e" -> -924 Exp[2 Pi I/4], "twoM" -> -7|>,
                <|"e" -> (-1332 Exp[2 Pi I/12] + 666 Exp[2 Pi I 3/12]), "twoM" -> -3|>,
                <|"e" -> -2596 Exp[2 Pi I/4], "twoM" -> 1|>,
                <|"e" -> (-1200 Exp[2 Pi I/12] + 600 Exp[2 Pi I 3/12]), "twoM" -> 5|>,
                <|"e" -> -324 Exp[2 Pi I/4], "twoM" -> 9|>,
                <|"e" -> (-18 Exp[2 Pi I/12] + 9 Exp[2 Pi I 3/12]), "twoM" -> 13|>,
                <|"e" -> 4 Exp[2 Pi I/4], "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (33 + 66 Exp[2 Pi I/3]), "twoM" -> -19|>,
                <|"e" -> -4999, "twoM" -> -15|>,
                <|"e" -> -21896, "twoM" -> -7|>,
                <|"e" -> (92378 + 184756 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -4862, "twoM" -> 1|>,
                <|"e" -> (-76024 + -152048 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 54128, "twoM" -> 9|>,
                <|"e" -> (-7939 + -15878 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> 2973, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -2973, "twoM" -> -17|>,
                <|"e" -> (7939 + 15878 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -54128, "twoM" -> -9|>,
                <|"e" -> (76024 + 152048 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 4862, "twoM" -> -1|>,
                <|"e" -> (-92378 + -184756 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 21896, "twoM" -> 7|>,
                <|"e" -> 4999, "twoM" -> 15|>,
                <|"e" -> (-33 + -66 Exp[2 Pi I/3]), "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -2973, "twoM" -> -17|>,
                <|"e" -> (-7939 + -15878 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> -54128, "twoM" -> -9|>,
                <|"e" -> (-76024 + -152048 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> 4862, "twoM" -> -1|>,
                <|"e" -> (92378 + 184756 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> 21896, "twoM" -> 7|>,
                <|"e" -> 4999, "twoM" -> 15|>,
                <|"e" -> (33 + 66 Exp[2 Pi I/3]), "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (33 + 66 Exp[2 Pi I/3]), "twoM" -> -19|>,
                <|"e" -> 4999, "twoM" -> -15|>,
                <|"e" -> 21896, "twoM" -> -7|>,
                <|"e" -> (92378 + 184756 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 4862, "twoM" -> 1|>,
                <|"e" -> (-76024 + -152048 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -54128, "twoM" -> 9|>,
                <|"e" -> (-7939 + -15878 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> -2973, "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -19|>,
                <|"e" -> (-51 + -102 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> 628, "twoM" -> -11|>,
                <|"e" -> (532 + 1064 Exp[2 Pi I/3]), "twoM" -> -7|>,
                <|"e" -> 78, "twoM" -> -3|>,
                <|"e" -> (-858 + -1716 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -572, "twoM" -> 5|>,
                <|"e" -> (132 + 264 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 121, "twoM" -> 13|>,
                <|"e" -> (-11 + -22 Exp[2 Pi I/3]), "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (11 + 22 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> -121, "twoM" -> -13|>,
                <|"e" -> (-132 + -264 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 572, "twoM" -> -5|>,
                <|"e" -> (858 + 1716 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -78, "twoM" -> 3|>,
                <|"e" -> (-532 + -1064 Exp[2 Pi I/3]), "twoM" -> 7|>,
                <|"e" -> -628, "twoM" -> 11|>,
                <|"e" -> (51 + 102 Exp[2 Pi I/3]), "twoM" -> 15|>,
                <|"e" -> -1, "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (-11 + -22 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> -121, "twoM" -> -13|>,
                <|"e" -> (132 + 264 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 572, "twoM" -> -5|>,
                <|"e" -> (-858 + -1716 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> -78, "twoM" -> 3|>,
                <|"e" -> (532 + 1064 Exp[2 Pi I/3]), "twoM" -> 7|>,
                <|"e" -> -628, "twoM" -> 11|>,
                <|"e" -> (-51 + -102 Exp[2 Pi I/3]), "twoM" -> 15|>,
                <|"e" -> -1, "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -19|>,
                <|"e" -> (-51 + -102 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> -628, "twoM" -> -11|>,
                <|"e" -> (532 + 1064 Exp[2 Pi I/3]), "twoM" -> -7|>,
                <|"e" -> -78, "twoM" -> -3|>,
                <|"e" -> (-858 + -1716 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 572, "twoM" -> 5|>,
                <|"e" -> (132 + 264 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -121, "twoM" -> 13|>,
                <|"e" -> (-11 + -22 Exp[2 Pi I/3]), "twoM" -> 17|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 39, "twoM" -> -19|>,
                <|"e" -> -8398, "twoM" -> -3|>,
                <|"e" -> -11628, "twoM" -> 5|>,
                <|"e" -> -513, "twoM" -> 13|>,
                <|"e" -> 20, "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 20, "twoM" -> -21|>,
                <|"e" -> -513, "twoM" -> -13|>,
                <|"e" -> -11628, "twoM" -> -5|>,
                <|"e" -> -8398, "twoM" -> 3|>,
                <|"e" -> 39, "twoM" -> 19|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -15|>,
                <|"e" -> 12, "twoM" -> -7|>,
                <|"e" -> -26, "twoM" -> 1|>,
                <|"e" -> 12, "twoM" -> 9|>,
                <|"e" -> 1, "twoM" -> 17|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "twoM" -> -17|>,
                <|"e" -> 12, "twoM" -> -9|>,
                <|"e" -> -26, "twoM" -> -1|>,
                <|"e" -> 12, "twoM" -> 7|>,
                <|"e" -> 1, "twoM" -> 15|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "E1h",
          "dim" -> 2,
          "from" -> <|"irrep" -> "E1hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 11, "twoM" -> -19|>,
                <|"e" -> 259, "twoM" -> -11|>,
                <|"e" -> 1430, "twoM" -> -3|>,
                <|"e" -> -610, "twoM" -> 5|>,
                <|"e" -> -65, "twoM" -> 13|>,
                <|"e" -> -1, "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "twoM" -> -21|>,
                <|"e" -> -65, "twoM" -> -13|>,
                <|"e" -> -610, "twoM" -> -5|>,
                <|"e" -> 1430, "twoM" -> 3|>,
                <|"e" -> 259, "twoM" -> 11|>,
                <|"e" -> 11, "twoM" -> 19|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 1|>,
          "kappa" -> 1,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 663, "twoM" -> -19|>,
                <|"e" -> 41990, "twoM" -> -3|>,
                <|"e" -> (-100776 + -201552 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 77520, "twoM" -> 5|>,
                <|"e" -> (-25840 + -51680 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 6555, "twoM" -> 13|>,
                <|"e" -> (-360 + -720 Exp[2 Pi I/3]), "twoM" -> 17|>,
                <|"e" -> 248, "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 248, "twoM" -> -21|>,
                <|"e" -> (-360 + -720 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> 6555, "twoM" -> -13|>,
                <|"e" -> (-25840 + -51680 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 77520, "twoM" -> -5|>,
                <|"e" -> (-100776 + -201552 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 41990, "twoM" -> 3|>,
                <|"e" -> 663, "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 248, "twoM" -> -21|>,
                <|"e" -> (360 + 720 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> 6555, "twoM" -> -13|>,
                <|"e" -> (25840 + 51680 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> 77520, "twoM" -> -5|>,
                <|"e" -> (100776 + 201552 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 41990, "twoM" -> 3|>,
                <|"e" -> 663, "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -663, "twoM" -> -19|>,
                <|"e" -> -41990, "twoM" -> -3|>,
                <|"e" -> (-100776 + -201552 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -77520, "twoM" -> 5|>,
                <|"e" -> (-25840 + -51680 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -6555, "twoM" -> 13|>,
                <|"e" -> (-360 + -720 Exp[2 Pi I/3]), "twoM" -> 17|>,
                <|"e" -> -248, "twoM" -> 21|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 2|>,
          "kappa" -> 2,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 4443 Exp[2 Pi I/4], "twoM" -> -19|>,
                <|"e" -> (-109502 Exp[2 Pi I/12] + 54751 Exp[2 Pi I 3/12]), "twoM" -> -15|>,
                <|"e" -> -594626 Exp[2 Pi I/4], "twoM" -> -3|>,
                <|"e" -> (-620364 Exp[2 Pi I/12] + 310182 Exp[2 Pi I 3/12]), "twoM" -> 1|>,
                <|"e" -> 620568 Exp[2 Pi I/4], "twoM" -> 5|>,
                <|"e" -> (413712 Exp[2 Pi I/12] + -206856 Exp[2 Pi I 3/12]), "twoM" -> 9|>,
                <|"e" -> -193905 Exp[2 Pi I/4], "twoM" -> 13|>,
                <|"e" -> (-11526 Exp[2 Pi I/12] + 5763 Exp[2 Pi I 3/12]), "twoM" -> 17|>,
                <|"e" -> -320 Exp[2 Pi I/4], "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -320 Exp[2 Pi I/4], "twoM" -> -21|>,
                <|"e" -> (-11526 Exp[2 Pi I/12] + 5763 Exp[2 Pi I 3/12]), "twoM" -> -17|>,
                <|"e" -> -193905 Exp[2 Pi I/4], "twoM" -> -13|>,
                <|"e" -> (413712 Exp[2 Pi I/12] + -206856 Exp[2 Pi I 3/12]), "twoM" -> -9|>,
                <|"e" -> 620568 Exp[2 Pi I/4], "twoM" -> -5|>,
                <|"e" -> (-620364 Exp[2 Pi I/12] + 310182 Exp[2 Pi I 3/12]), "twoM" -> -1|>,
                <|"e" -> -594626 Exp[2 Pi I/4], "twoM" -> 3|>,
                <|"e" -> (-109502 Exp[2 Pi I/12] + 54751 Exp[2 Pi I 3/12]), "twoM" -> 15|>,
                <|"e" -> 4443 Exp[2 Pi I/4], "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 320 Exp[2 Pi I/4], "twoM" -> -21|>,
                <|"e" -> (-11526 Exp[2 Pi I/12] + 5763 Exp[2 Pi I 3/12]), "twoM" -> -17|>,
                <|"e" -> 193905 Exp[2 Pi I/4], "twoM" -> -13|>,
                <|"e" -> (413712 Exp[2 Pi I/12] + -206856 Exp[2 Pi I 3/12]), "twoM" -> -9|>,
                <|"e" -> -620568 Exp[2 Pi I/4], "twoM" -> -5|>,
                <|"e" -> (-620364 Exp[2 Pi I/12] + 310182 Exp[2 Pi I 3/12]), "twoM" -> -1|>,
                <|"e" -> 594626 Exp[2 Pi I/4], "twoM" -> 3|>,
                <|"e" -> (-109502 Exp[2 Pi I/12] + 54751 Exp[2 Pi I 3/12]), "twoM" -> 15|>,
                <|"e" -> -4443 Exp[2 Pi I/4], "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> 4443 Exp[2 Pi I/4], "twoM" -> -19|>,
                <|"e" -> (109502 Exp[2 Pi I/12] + -54751 Exp[2 Pi I 3/12]), "twoM" -> -15|>,
                <|"e" -> -594626 Exp[2 Pi I/4], "twoM" -> -3|>,
                <|"e" -> (620364 Exp[2 Pi I/12] + -310182 Exp[2 Pi I 3/12]), "twoM" -> 1|>,
                <|"e" -> 620568 Exp[2 Pi I/4], "twoM" -> 5|>,
                <|"e" -> (-413712 Exp[2 Pi I/12] + 206856 Exp[2 Pi I 3/12]), "twoM" -> 9|>,
                <|"e" -> -193905 Exp[2 Pi I/4], "twoM" -> 13|>,
                <|"e" -> (11526 Exp[2 Pi I/12] + -5763 Exp[2 Pi I 3/12]), "twoM" -> 17|>,
                <|"e" -> -320 Exp[2 Pi I/4], "twoM" -> 21|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 3|>,
          "kappa" -> 3,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 363, "twoM" -> -19|>,
                <|"e" -> (-9020 + -18040 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> -102831, "twoM" -> -11|>,
                <|"e" -> 167310, "twoM" -> -3|>,
                <|"e" -> (56680 + 113360 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> -53310, "twoM" -> 5|>,
                <|"e" -> (-50784 + -101568 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> -13065, "twoM" -> 13|>,
                <|"e" -> (4660 + 9320 Exp[2 Pi I/3]), "twoM" -> 17|>,
                <|"e" -> -3, "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -3, "twoM" -> -21|>,
                <|"e" -> (4660 + 9320 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> -13065, "twoM" -> -13|>,
                <|"e" -> (-50784 + -101568 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> -53310, "twoM" -> -5|>,
                <|"e" -> (56680 + 113360 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 167310, "twoM" -> 3|>,
                <|"e" -> -102831, "twoM" -> 11|>,
                <|"e" -> (-9020 + -18040 Exp[2 Pi I/3]), "twoM" -> 15|>,
                <|"e" -> 363, "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -3, "twoM" -> -21|>,
                <|"e" -> (-4660 + -9320 Exp[2 Pi I/3]), "twoM" -> -17|>,
                <|"e" -> -13065, "twoM" -> -13|>,
                <|"e" -> (50784 + 101568 Exp[2 Pi I/3]), "twoM" -> -9|>,
                <|"e" -> -53310, "twoM" -> -5|>,
                <|"e" -> (-56680 + -113360 Exp[2 Pi I/3]), "twoM" -> -1|>,
                <|"e" -> 167310, "twoM" -> 3|>,
                <|"e" -> -102831, "twoM" -> 11|>,
                <|"e" -> (9020 + 18040 Exp[2 Pi I/3]), "twoM" -> 15|>,
                <|"e" -> 363, "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> -363, "twoM" -> -19|>,
                <|"e" -> (-9020 + -18040 Exp[2 Pi I/3]), "twoM" -> -15|>,
                <|"e" -> 102831, "twoM" -> -11|>,
                <|"e" -> -167310, "twoM" -> -3|>,
                <|"e" -> (56680 + 113360 Exp[2 Pi I/3]), "twoM" -> 1|>,
                <|"e" -> 53310, "twoM" -> 5|>,
                <|"e" -> (-50784 + -101568 Exp[2 Pi I/3]), "twoM" -> 9|>,
                <|"e" -> 13065, "twoM" -> 13|>,
                <|"e" -> (4660 + 9320 Exp[2 Pi I/3]), "twoM" -> 17|>,
                <|"e" -> 3, "twoM" -> 21|>
              },
              "mu" -> 4
            |>
          }
        |>,
        <|
          "corepresentation" -> "1G3h",
          "dim" -> 4,
          "from" -> <|"irrep" -> "1G3hg", "kappa" -> 4|>,
          "kappa" -> 4,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (7 + 14 Exp[2 Pi I/3]), "twoM" -> -19|>,
                <|"e" -> 14, "twoM" -> -15|>,
                <|"e" -> (-77 + -154 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> -1368, "twoM" -> -7|>,
                <|"e" -> (-546 + -1092 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> -364, "twoM" -> 1|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> 168, "twoM" -> 9|>,
                <|"e" -> (91 + 182 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> 14, "twoM" -> 17|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 21|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> -21|>,
                <|"e" -> 14, "twoM" -> -17|>,
                <|"e" -> (91 + 182 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 168, "twoM" -> -9|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -364, "twoM" -> -1|>,
                <|"e" -> (-546 + -1092 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1368, "twoM" -> 7|>,
                <|"e" -> (-77 + -154 Exp[2 Pi I/3]), "twoM" -> 11|>,
                <|"e" -> 14, "twoM" -> 15|>,
                <|"e" -> (7 + 14 Exp[2 Pi I/3]), "twoM" -> 19|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "twoM" -> -21|>,
                <|"e" -> 14, "twoM" -> -17|>,
                <|"e" -> (-91 + -182 Exp[2 Pi I/3]), "twoM" -> -13|>,
                <|"e" -> 168, "twoM" -> -9|>,
                <|"e" -> (-14 + -28 Exp[2 Pi I/3]), "twoM" -> -5|>,
                <|"e" -> -364, "twoM" -> -1|>,
                <|"e" -> (546 + 1092 Exp[2 Pi I/3]), "twoM" -> 3|>,
                <|"e" -> -1368, "twoM" -> 7|>,
                <|"e" -> (77 + 154 Exp[2 Pi I/3]), "twoM" -> 11|>,
                <|"e" -> 14, "twoM" -> 15|>,
                <|"e" -> (-7 + -14 Exp[2 Pi I/3]), "twoM" -> 19|>
              },
              "mu" -> 3
            |>,
            <|
              "components" -> {
                <|"e" -> (7 + 14 Exp[2 Pi I/3]), "twoM" -> -19|>,
                <|"e" -> -14, "twoM" -> -15|>,
                <|"e" -> (-77 + -154 Exp[2 Pi I/3]), "twoM" -> -11|>,
                <|"e" -> 1368, "twoM" -> -7|>,
                <|"e" -> (-546 + -1092 Exp[2 Pi I/3]), "twoM" -> -3|>,
                <|"e" -> 364, "twoM" -> 1|>,
                <|"e" -> (14 + 28 Exp[2 Pi I/3]), "twoM" -> 5|>,
                <|"e" -> -168, "twoM" -> 9|>,
                <|"e" -> (91 + 182 Exp[2 Pi I/3]), "twoM" -> 13|>,
                <|"e" -> -14, "twoM" -> 17|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "twoM" -> 21|>
              },
              "mu" -> 4
            |>
          }
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "from" -> "double/2Th#/subduction_basis",
    "full_set" -> "double/2Th#/subduction_basis/full_set",
    "status" -> "split"
  |>,
  "subduction_corepresentations" -> <|
    "g" -> {
      <|"1G3h" -> 0, "E1h" -> 1|>,
      <|"1G3h" -> 1, "E1h" -> 0|>,
      <|"1G3h" -> 1, "E1h" -> 1|>,
      <|"1G3h" -> 1, "E1h" -> 2|>,
      <|"1G3h" -> 2, "E1h" -> 1|>,
      <|"1G3h" -> 2, "E1h" -> 2|>,
      <|"1G3h" -> 2, "E1h" -> 3|>
    },
    "twoJ_max" -> 13,
    "u" -> {
      <|"1G3h" -> 0, "E1h" -> 1|>,
      <|"1G3h" -> 1, "E1h" -> 0|>,
      <|"1G3h" -> 1, "E1h" -> 1|>,
      <|"1G3h" -> 1, "E1h" -> 2|>,
      <|"1G3h" -> 2, "E1h" -> 1|>,
      <|"1G3h" -> 2, "E1h" -> 2|>,
      <|"1G3h" -> 2, "E1h" -> 3|>
    }
  |>,
  "subgroup_lattice" -> <|
    "lattice" -> "magnetic/Th-T#/subgroup_lattice",
    "nodes" -> {
      <|
        "centralizer" -> "n14",
        "class_size" -> 1,
        "covers" -> {},
        "id" -> "n00",
        "kind" -> "section",
        "magnetic_type" -> "I",
        "node" -> "n00",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 1,
        "record" -> "double/C1#",
        "symbol" -> "C_1"
      |>,
      <|
        "centralizer" -> "n14",
        "class_size" -> 1,
        "covers" -> {"n00"},
        "id" -> "n01",
        "kind" -> "preimage",
        "magnetic_type" -> "I",
        "node" -> "n00",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 2,
        "record" -> "double/2C1#",
        "symbol" -> "2C_1"
      |>,
      <|
        "centralizer" -> "n09",
        "class_size" -> 6,
        "covers" -> {"n00"},
        "id" -> "n02",
        "kind" -> "section",
        "magnetic_type" -> "III",
        "node" -> "n03",
        "normal" -> False,
        "normalizer" -> "n09",
        "order" -> 2,
        "record" -> "magnetic-double/C1v-C1#",
        "symbol" -> "C_1v(C_1)"
      |>,
      <|
        "centralizer" -> "n11",
        "class_size" -> 4,
        "covers" -> {"n00"},
        "id" -> "n03",
        "kind" -> "section",
        "magnetic_type" -> "I",
        "node" -> "n04",
        "normal" -> False,
        "normalizer" -> "n11",
        "order" -> 3,
        "record" -> "double/C3#",
        "symbol" -> "C_3"
      |>,
      <|
        "centralizer" -> "n09",
        "class_size" -> 3,
        "covers" -> {"n01"},
        "id" -> "n04",
        "kind" -> "preimage",
        "magnetic_type" -> "I",
        "node" -> "n01",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 4,
        "record" -> "double/2C2#",
        "symbol" -> "2C_2"
      |>,
      <|
        "centralizer" -> "n14",
        "class_size" -> 1,
        "covers" -> {"n01"},
        "id" -> "n05",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n02",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 4,
        "record" -> "magnetic-double/2S2-C1#",
        "symbol" -> "2S_2(C_1)"
      |>,
      <|
        "centralizer" -> "n09",
        "class_size" -> 3,
        "covers" -> {"n01", "n02"},
        "id" -> "n06",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n03",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 4,
        "record" -> "magnetic-double/2C1v-C1#",
        "symbol" -> "2C_1v(C_1)"
      |>,
      <|
        "centralizer" -> "n11",
        "class_size" -> 4,
        "covers" -> {"n01", "n03"},
        "id" -> "n07",
        "kind" -> "preimage",
        "magnetic_type" -> "I",
        "node" -> "n04",
        "normal" -> False,
        "normalizer" -> "n11",
        "order" -> 6,
        "record" -> "double/2C3#",
        "symbol" -> "2C_3"
      |>,
      <|
        "centralizer" -> "n05",
        "class_size" -> 1,
        "covers" -> {"n04"},
        "id" -> "n08",
        "kind" -> "preimage",
        "magnetic_type" -> "I",
        "node" -> "n05",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 8,
        "record" -> "double/2D2#",
        "symbol" -> "2D_2"
      |>,
      <|
        "centralizer" -> "n09",
        "class_size" -> 3,
        "covers" -> {"n04", "n05", "n06"},
        "id" -> "n09",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n06",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 8,
        "record" -> "magnetic-double/2C2h-C2#",
        "symbol" -> "2C_2h(C_2)"
      |>,
      <|
        "centralizer" -> "n05",
        "class_size" -> 3,
        "covers" -> {"n04", "n06"},
        "id" -> "n10",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n07",
        "normal" -> False,
        "normalizer" -> "n12",
        "order" -> 8,
        "record" -> "magnetic-double/2C2v-C2#",
        "symbol" -> "2C_2v(C_2)"
      |>,
      <|
        "centralizer" -> "n11",
        "class_size" -> 4,
        "covers" -> {"n05", "n07"},
        "id" -> "n11",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n08",
        "normal" -> False,
        "normalizer" -> "n11",
        "order" -> 12,
        "record" -> "magnetic-double/2S6-C3#",
        "symbol" -> "2S_6(C_3)"
      |>,
      <|
        "centralizer" -> "n05",
        "class_size" -> 1,
        "covers" -> {"n08", "n09", "n10"},
        "id" -> "n12",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n09",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 16,
        "record" -> "magnetic-double/2D2h-D2#",
        "symbol" -> "2D_2h(D_2)"
      |>,
      <|
        "centralizer" -> "n05",
        "class_size" -> 1,
        "covers" -> {"n07", "n08"},
        "id" -> "n13",
        "kind" -> "preimage",
        "magnetic_type" -> "I",
        "node" -> "n10",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 24,
        "record" -> "double/2T#",
        "symbol" -> "2T"
      |>,
      <|
        "centralizer" -> "n05",
        "class_size" -> 1,
        "covers" -> {"n11", "n12", "n13"},
        "id" -> "n14",
        "kind" -> "preimage",
        "magnetic_type" -> "III",
        "node" -> "n11",
        "normal" -> True,
        "normalizer" -> "n14",
        "order" -> 48,
        "record" -> "magnetic-double/2Th-T#",
        "symbol" -> "2T_h(T)"
      |>
    }
  |>,
  "symmetrized_powers" -> {
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "A", "multiplicity" -> 1|>},
      "corepresentation" -> "E1h",
      "symmetrized_cube" -> {<|"corepresentation" -> "1G3h", "multiplicity" -> 1|>},
      "symmetrized_square" -> {<|"corepresentation" -> "T", "multiplicity" -> 1|>}
    |>,
    <|
      "antisymmetrized_square" -> {
        <|"corepresentation" -> "A", "multiplicity" -> 1|>,
        <|"corepresentation" -> "1E", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T", "multiplicity" -> 1|>
      },
      "corepresentation" -> "1G3h",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "E1h", "multiplicity" -> 2|>,
        <|"corepresentation" -> "1G3h", "multiplicity" -> 4|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T", "multiplicity" -> 3|>
      }
    |>
  },
  "unitary_irreps" -> "double/2T#/character_table/irreps",
  "vector_corepresentations" -> "magnetic/Th-T#/corepresentations",
  "vector_products" -> "magnetic/Th-T#/fusion",
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 3, "2,1" -> 5, "2,2" -> 4, "3,1" -> 3|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 3, "2,1" -> 5, "2,2" -> 4, "3,1" -> 3|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 7, "2,1" -> 5, "2,2" -> 4, "3,1" -> 7|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 5, "1,3" -> 7, "2,1" -> 1, "2,2" -> 4, "3,1" -> 7|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "E1h",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 16, "1,3" -> 16, "2,1" -> 16, "2,2" -> 20, "3,1" -> 16|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 16, "1,3" -> 16, "2,1" -> 16, "2,2" -> 20, "3,1" -> 16|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 7, "1,2" -> 8, "1,3" -> 24, "2,1" -> 16, "2,2" -> 20, "3,1" -> 24|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 7, "1,2" -> 16, "1,3" -> 24, "2,1" -> 8, "2,2" -> 20, "3,1" -> 24|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "1G3h",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 3, "2,1" -> 5, "2,2" -> 4, "3,1" -> 3|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 3, "2,1" -> 5, "2,2" -> 4, "3,1" -> 3|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 7, "2,1" -> 5, "2,2" -> 4, "3,1" -> 7|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 5, "1,3" -> 7, "2,1" -> 1, "2,2" -> 4, "3,1" -> 7|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(1/2)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 1, 0, 2, 0, 2, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 16, "1,3" -> 16, "2,1" -> 16, "2,2" -> 20, "3,1" -> 16|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 16, "1,3" -> 16, "2,1" -> 16, "2,2" -> 20, "3,1" -> 16|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 7, "1,2" -> 8, "1,3" -> 24, "2,1" -> 16, "2,2" -> 20, "3,1" -> 24|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 7, "1,2" -> 16, "1,3" -> 24, "2,1" -> 8, "2,2" -> 20, "3,1" -> 24|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(3/2)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 6}, "numerator" -> {1, 3, 2, 4, 2, 2, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1, 0, 1}|>
      |>
    |>
  }
|>;
