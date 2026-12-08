(* Oh-Td (O_h(T_d)): data/json/Oh-Td.json as a Wolfram Language association. *)
(* Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2). *)
o3m = <|
  "clebsch_gordan" -> <|
    "corepresentations" -> {"A1", "A2", "E", "T1", "T2"},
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
            "pointer" -> "rotation/Td#/clebsch_gordan/products/0/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "A2",
        "couplings" -> {
          <|
            "c" -> "A2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/1/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1",
        "b" -> "E",
        "couplings" -> {
          <|
            "c" -> "E",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/2/couplings/0",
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
            "pointer" -> "rotation/Td#/clebsch_gordan/products/3/couplings/0",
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
            "pointer" -> "rotation/Td#/clebsch_gordan/products/4/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2",
        "b" -> "A2",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/5/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2",
        "b" -> "E",
        "couplings" -> {
          <|
            "c" -> "E",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/6/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2",
        "b" -> "T1",
        "couplings" -> {
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/7/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2",
        "b" -> "T2",
        "couplings" -> {
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/8/couplings/0",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E",
        "b" -> "E",
        "couplings" -> {
          <|
            "c" -> "A1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/9/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "A2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/9/couplings/1",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "E",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/9/couplings/2",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E",
        "b" -> "T1",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 3|>, <|"e" -> -1, "i" -> 2, "k" -> 3|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 3|>, <|"e" -> 1, "i" -> 2, "k" -> 3|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E",
        "b" -> "T2",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "T1",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 3|>, <|"e" -> 1, "i" -> 2, "k" -> 3|>}
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "T2",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 1|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 2|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>
                }
              |>,
              <|
                "mu" -> 3,
                "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 3|>, <|"e" -> -1, "i" -> 2, "k" -> 3|>}
              |>
            },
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
            "pointer" -> "rotation/Td#/clebsch_gordan/products/12/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 3,
            "c" -> "E",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/12/couplings/2",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/12/couplings/3",
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T2",
        "couplings" -> {
          <|
            "c" -> "A2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/13/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 3,
            "c" -> "E",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (-1 + -1 Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> 1, "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/13/couplings/2",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/13/couplings/3",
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
            "pointer" -> "rotation/Td#/clebsch_gordan/products/14/couplings/0",
            "separation" -> "unique"
          |>,
          <|
            "N" -> 3,
            "c" -> "E",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 1, "k" -> 1|>,
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 3|>
                }
              |>,
              <|
                "mu" -> 2,
                "terms" -> {
                  <|"e" -> -1 Exp[2 Pi I/3], "i" -> 1, "k" -> 1|>,
                  <|"e" -> (1 + Exp[2 Pi I/3]), "i" -> 2, "k" -> 2|>,
                  <|"e" -> -1, "i" -> 3, "k" -> 3|>
                }
              |>
            },
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T1",
            "kappa" -> 1,
            "phase" -> "1",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/14/couplings/2",
            "separation" -> "unique"
          |>,
          <|
            "c" -> "T2",
            "kappa" -> 1,
            "phase" -> "i",
            "pointer" -> "rotation/Td#/clebsch_gordan/products/14/couplings/3",
            "separation" -> "unique"
          |>
        }
      |>
    }
  |>,
  "corepresentation_table" -> <|
    "characters" -> {
      {1, 1, 1, 1, 1},
      {1, 1, 1, -1, -1},
      {2, -1, 2, 0, 0},
      {3, 0, -1, 1, -1},
      {3, 0, -1, -1, 1}
    },
    "classes" -> {{"E"}, {"C3"}, {"C2"}, {"S4"}, {"sd"}},
    "rows" -> {{"A1"}, {"A2"}, {"E"}, {"T1"}, {"T2"}}
  |>,
  "corepresentations" -> {
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "A1"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "A2"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{1, 0}, {0, 1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "E"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{0, -1, 0}, {1, 0, 0}, {0, 0, 1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "T1"
    |>,
    <|
      "N" -> <|"N" -> 1, "matrix" -> {{0, -1, 0}, {1, 0, 0}, {0, 0, 1}}|>,
      "case" -> "a",
      "indicator" -> 1,
      "irrep" -> "T2"
    |>
  },
  "frame" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "node" -> "n31"|>,
  "fusion" -> <|
    "corepresentations" -> {"A1", "A2", "E", "T1", "T2"},
    "products" -> {
      <|
        "a" -> "A1",
        "b" -> "A1",
        "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "A2",
        "terms" -> {<|"corepresentation" -> "A2", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E",
        "terms" -> {<|"corepresentation" -> "E", "multiplicity" -> 1|>}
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
        "a" -> "A2",
        "b" -> "A2",
        "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E",
        "terms" -> {<|"corepresentation" -> "E", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "T1",
        "terms" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "T2",
        "terms" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
      |>,
      <|
        "a" -> "E",
        "b" -> "E",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "A2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "E", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "E",
        "b" -> "T1",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "E",
        "b" -> "T2",
        "terms" -> {
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T1",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "E", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T1",
        "b" -> "T2",
        "terms" -> {
          <|"corepresentation" -> "A2", "multiplicity" -> 1|>,
          <|"corepresentation" -> "E", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>
        }
      |>,
      <|
        "a" -> "T2",
        "b" -> "T2",
        "terms" -> {
          <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "E", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
          <|"corepresentation" -> "T2", "multiplicity" -> 1|>
        }
      |>
    }
  |>,
  "group" -> <|
    "G" -> "rotation/Oh#",
    "H" -> "rotation/Td#",
    "abstract_type" -> "rotation/Oh#/group/abstract_type",
    "allowed_properties" -> {
      <|
        "irrep" -> "A2u",
        "jahn" -> "aV[V2]",
        "properties" -> {"the piezotoroidic effect", "the imaginary part of second-harmonic generation"},
        "spaces" -> {"piezoelectric"}
      |>,
      <|
        "irrep" -> "A2u",
        "jahn" -> "a[V2]V",
        "properties" -> {"spontaneous gyrotropic birefringence"},
        "spaces" -> {"piezoelectric"}
      |>,
      <|
        "irrep" -> "A2u",
        "jahn" -> "aV3",
        "properties" -> {"the imaginary part of the second-order susceptibility"},
        "spaces" -> {"polar-1", "axial-2", "piezoelectric"}
      |>
    },
    "antiunitary_character" -> "A2u",
    "centralizer" -> <|"normalizer_index" -> 24, "symbol" -> "C_i1'"|>,
    "gap_smallgroup_id" -> "rotation/Oh#/group/gap_smallgroup_id",
    "hermann_mauguin" -> "m'-3'm",
    "images" -> <|
      "axial_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/O#"|>,
      "axial_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Oh#"|>,
      "polar_even" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Oh#"|>,
      "polar_odd" -> <|"matrix" -> {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, "record" -> "rotation/Td#"|>
    |>,
    "magnetic_type" -> "III",
    "node" -> "n31",
    "normalizer" -> <|"index" -> 2, "symbol" -> "O_h1'"|>,
    "preimage" -> "magnetic-double/2Oh-Td#",
    "symbol" -> "O_h(T_d)",
    "symmetry_number" -> "rotation/Oh#/group/symmetry_number"
  |>,
  "invariants" -> <|
    "bases" -> "rotation/Oh#/subduction_basis",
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
        "corepresentation" -> "A2",
        "dim" -> 1,
        "generators" -> {<|"components" -> {<|"e" -> 1, "exponents" -> "2"|>}, "degree" -> 2|>},
        "hilbert_series" -> <|"denominator" -> {2}, "numerator" -> {1}|>
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "corepresentation" -> "E",
        "dim" -> 2,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "exponents" -> "1,1"|>}, "degree" -> 2|>,
          <|
            "components" -> {<|"e" -> 1, "exponents" -> "3,0"|>, <|"e" -> 1, "exponents" -> "0,3"|>},
            "degree" -> 3
          |>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/Td#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          "numerator" -> "rotation/Td#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        |>
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "conjugator" -> "rotation/Td#/subduction_unitary/levels/1/chain/image/conjugator",
        "corepresentation" -> "T1",
        "dim" -> 3,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 2|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 2|>}, "degree" -> 4|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 6|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 4|>}, "degree" -> 9|>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/Td#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          "numerator" -> "rotation/Td#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        |>,
        "ring" -> "rotation/O#/invariants"
      |>,
      <|
        "case" -> "a",
        "complete" -> True,
        "conjugator" -> "rotation/Td#/subduction_unitary/levels/2/chain/image/conjugator",
        "corepresentation" -> "T2",
        "dim" -> 3,
        "generators" -> {
          <|"components" -> {<|"e" -> 1, "generator" -> 1|>}, "degree" -> 2|>,
          <|"components" -> {<|"e" -> Exp[2 Pi I/4], "generator" -> 2|>}, "degree" -> 3|>,
          <|"components" -> {<|"e" -> 1, "generator" -> 3|>}, "degree" -> 4|>
        },
        "hilbert_series" -> <|
          "denominator" -> "rotation/Td#/subduction_unitary/levels/2/symmetric/generating_function/denominator",
          "numerator" -> "rotation/Td#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients"
        |>,
        "ring" -> "rotation/Td#/invariants"
      |>
    },
    "multipoles" -> {
      <|
        "J" -> 0,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/0/A1g"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/1/A1g"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/2/A1g"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/3/A1g"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/4/A1g"
      |>,
      <|
        "J" -> 0,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/0/A1g"
      |>,
      <|
        "J" -> 1,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/1/A1g"
      |>,
      <|
        "J" -> 2,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/2/A1g"
      |>,
      <|
        "J" -> 3,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/3/A1g"
      |>,
      <|
        "J" -> 4,
        "kind" -> "electric-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/4/A1g"
      |>,
      <|
        "J" -> 0,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/0/A2u"
      |>,
      <|
        "J" -> 1,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/1/A2u"
      |>,
      <|
        "J" -> 2,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/2/A2u"
      |>,
      <|
        "J" -> 3,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/3/A2u"
      |>,
      <|
        "J" -> 4,
        "kind" -> "magnetic-toroidal",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/4/A2u"
      |>,
      <|
        "J" -> 0,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/0/A2u"
      |>,
      <|
        "J" -> 1,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/1/A2u"
      |>,
      <|
        "J" -> 2,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/2/A2u"
      |>,
      <|
        "J" -> 3,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/g/table/3/A2u"
      |>,
      <|
        "J" -> 4,
        "kind" -> "magnetic",
        "multiplicity" -> "rotation/Oh#/subduction_o3/parities/u/table/4/A2u"
      |>
    },
    "rings" -> <|
      "axial_even" -> "rotation/O#/invariants",
      "axial_odd" -> "rotation/Oh#/invariants",
      "polar_even" -> "rotation/Oh#/invariants",
      "polar_odd" -> "rotation/Td#/invariants"
    |>,
    "two_vectors" -> <|
      "counts" -> {
        <|"a" -> 1, "b" -> 1, "count" -> 0|>,
        <|"a" -> 1, "b" -> 2, "count" -> 0|>,
        <|"a" -> 1, "b" -> 3, "count" -> 1|>,
        <|"a" -> 1, "b" -> 4, "count" -> 0|>,
        <|"a" -> 1, "b" -> 5, "count" -> 2|>,
        <|"a" -> 2, "b" -> 1, "count" -> 0|>,
        <|"a" -> 2, "b" -> 2, "count" -> 3|>,
        <|"a" -> 2, "b" -> 3, "count" -> 0|>,
        <|"a" -> 2, "b" -> 4, "count" -> 6|>,
        <|"a" -> 3, "b" -> 1, "count" -> 1|>,
        <|"a" -> 3, "b" -> 2, "count" -> 0|>,
        <|"a" -> 3, "b" -> 3, "count" -> 4|>,
        <|"a" -> 4, "b" -> 1, "count" -> 0|>,
        <|"a" -> 4, "b" -> 2, "count" -> 6|>,
        <|"a" -> 5, "b" -> 1, "count" -> 2|>
      },
      "kinds" -> {"polar_even", "axial_odd"},
      "polynomials" -> {
        <|"a" -> 1, "b" -> 1, "basis" -> {}|>,
        <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
        <|
          "a" -> 1,
          "b" -> 3,
          "basis" -> {
            <|
              "0,0,1;0,2,1" -> -1,
              "0,0,1;2,0,1" -> 1,
              "0,1,0;0,1,2" -> 1,
              "0,1,0;2,1,0" -> -1,
              "1,0,0;1,0,2" -> -1,
              "1,0,0;1,2,0" -> 1
            |>
          }
        |>,
        <|"a" -> 2, "b" -> 1, "basis" -> {}|>,
        "rotation/Oh#/invariants/vector_pairs/1/polynomials/4",
        <|
          "a" -> 3,
          "b" -> 1,
          "basis" -> {
            <|
              "0,1,2;0,1,0" -> -1,
              "0,2,1;0,0,1" -> 1,
              "1,0,2;1,0,0" -> 1,
              "1,2,0;1,0,0" -> -1,
              "2,0,1;0,0,1" -> -1,
              "2,1,0;0,1,0" -> 1
            |>
          }
        |>
      }
    |>,
    "vector_pairs" -> {
      <|
        "counts" -> "rotation/Oh#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_even", "polar_even"},
        "polynomials" -> "rotation/Oh#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 0|>,
          <|"a" -> 1, "b" -> 2, "count" -> 0|>,
          <|"a" -> 1, "b" -> 3, "count" -> 0|>,
          <|"a" -> 1, "b" -> 4, "count" -> 0|>,
          <|"a" -> 1, "b" -> 5, "count" -> 0|>,
          <|"a" -> 2, "b" -> 1, "count" -> 1|>,
          <|"a" -> 2, "b" -> 2, "count" -> 3|>,
          <|"a" -> 2, "b" -> 3, "count" -> 3|>,
          <|"a" -> 2, "b" -> 4, "count" -> 6|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 0|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 2|>,
          <|"a" -> 4, "b" -> 2, "count" -> 6|>,
          <|"a" -> 5, "b" -> 1, "count" -> 0|>
        },
        "kinds" -> {"polar_even", "polar_odd"},
        "polynomials" -> {
          <|"a" -> 1, "b" -> 1, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 2, "basis" -> {}|>,
          <|"a" -> 1, "b" -> 3, "basis" -> {}|>,
          <|
            "a" -> 2,
            "b" -> 1,
            "basis" -> {<|"0,1,1;1,0,0" -> 1, "1,0,1;0,1,0" -> 1, "1,1,0;0,0,1" -> 1|>}
          |>,
          "rotation/Oh#/invariants/vector_pairs/0/polynomials/4",
          <|"a" -> 3, "b" -> 1, "basis" -> {}|>
        }
      |>,
      <|
        "counts" -> "rotation/Oh#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_even", "axial_even"},
        "polynomials" -> "rotation/Oh#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Td#/invariants/vector_pairs/0/counts",
        "kinds" -> {"polar_odd", "polar_odd"},
        "polynomials" -> "rotation/Td#/invariants/vector_pairs/0/polynomials"
      |>,
      <|
        "counts" -> "rotation/Td#/invariants/vector_pairs/1/counts",
        "kinds" -> {"polar_odd", "axial_even"},
        "polynomials" -> "rotation/Td#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 0|>,
          <|"a" -> 1, "b" -> 2, "count" -> 1|>,
          <|"a" -> 1, "b" -> 3, "count" -> 0|>,
          <|"a" -> 1, "b" -> 4, "count" -> 2|>,
          <|"a" -> 1, "b" -> 5, "count" -> 0|>,
          <|"a" -> 2, "b" -> 1, "count" -> 0|>,
          <|"a" -> 2, "b" -> 2, "count" -> 3|>,
          <|"a" -> 2, "b" -> 3, "count" -> 0|>,
          <|"a" -> 2, "b" -> 4, "count" -> 6|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 3|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 0|>,
          <|"a" -> 4, "b" -> 2, "count" -> 6|>,
          <|"a" -> 5, "b" -> 1, "count" -> 0|>
        },
        "kinds" -> {"polar_odd", "axial_odd"},
        "polynomials" -> {
          <|"a" -> 1, "b" -> 1, "basis" -> {}|>,
          <|
            "a" -> 1,
            "b" -> 2,
            "basis" -> {<|"0,0,1;1,1,0" -> 1, "0,1,0;1,0,1" -> 1, "1,0,0;0,1,1" -> 1|>}
          |>,
          <|"a" -> 1, "b" -> 3, "basis" -> {}|>,
          <|"a" -> 2, "b" -> 1, "basis" -> {}|>,
          "rotation/Oh#/invariants/vector_pairs/1/polynomials/4",
          <|"a" -> 3, "b" -> 1, "basis" -> {}|>
        }
      |>,
      <|
        "counts" -> "rotation/Oh#/invariants/vector_pairs/2/counts",
        "kinds" -> {"axial_even", "axial_even"},
        "polynomials" -> "rotation/Oh#/invariants/vector_pairs/2/polynomials"
      |>,
      <|
        "counts" -> {
          <|"a" -> 1, "b" -> 1, "count" -> 0|>,
          <|"a" -> 1, "b" -> 2, "count" -> 0|>,
          <|"a" -> 1, "b" -> 3, "count" -> 0|>,
          <|"a" -> 1, "b" -> 4, "count" -> 1|>,
          <|"a" -> 1, "b" -> 5, "count" -> 0|>,
          <|"a" -> 2, "b" -> 1, "count" -> 0|>,
          <|"a" -> 2, "b" -> 2, "count" -> 3|>,
          <|"a" -> 2, "b" -> 3, "count" -> 0|>,
          <|"a" -> 2, "b" -> 4, "count" -> 6|>,
          <|"a" -> 3, "b" -> 1, "count" -> 0|>,
          <|"a" -> 3, "b" -> 2, "count" -> 1|>,
          <|"a" -> 3, "b" -> 3, "count" -> 0|>,
          <|"a" -> 4, "b" -> 1, "count" -> 0|>,
          <|"a" -> 4, "b" -> 2, "count" -> 6|>,
          <|"a" -> 5, "b" -> 1, "count" -> 0|>
        },
        "kinds" -> {"axial_even", "axial_odd"},
        "polynomials" -> "rotation/Oh#/invariants/vector_pairs/1/polynomials"
      |>,
      <|
        "counts" -> "rotation/Oh#/invariants/vector_pairs/0/counts",
        "kinds" -> {"axial_odd", "axial_odd"},
        "polynomials" -> "rotation/Oh#/invariants/vector_pairs/0/polynomials"
      |>
    }
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/Oh-Td.json.gz",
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
          "electric" -> <|"count" -> {1, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 6}, "numerator" -> {1}|>,
          "electric-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 1,
        "kramers" -> False,
        "level" -> "A2",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|
          "first_rank_splitting" -> <||>,
          "g_matrix_rank" -> 0,
          "operator_span" -> 0,
          "splits_first_order" -> <||>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 6}, "numerator" -> {1}|>,
          "electric-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 0, 0, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 1}|>
        |>
      |>,
      <|
        "case" -> "a",
        "dimension" -> 2,
        "kramers" -> False,
        "level" -> "E",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "A1u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 0,
          "first_rank_splitting" -> <|"even" -> 0, "odd" -> 2|>,
          "g_matrix_rank" -> 0,
          "octupolar" -> 1,
          "operator_span" -> 0,
          "splits_first_order" -> <|"electric" -> {2}, "electric-toroidal" -> {0}, "magnetic" -> {2}|>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 1, 0, 2}|>,
          "electric-toroidal" -> <|"count" -> {1, 0, 0, 0, 1}|>,
          "magnetic" -> <|"count" -> {0, 0, 1, 1, 1}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 0, 0, 1, 0}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 0, 0, 0, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 0, 0, 0, 0, 1, 0, 1, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 1, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {4, 6}, "numerator" -> {0, 0, 0, 1, 0, 1, 1, 1}|>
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
            <|"irrep" -> "Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "T2g", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 1, 1, 1}|>,
          "magnetic" -> <|"count" -> {0, 1, 1, 1, 2}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 2, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 0, 1, 1, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 0, 1, 1}|>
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
            <|"irrep" -> "Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "T2g", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 1, 1, 1}|>,
          "magnetic" -> <|"count" -> {0, 1, 1, 1, 2}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 2, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 0, 1, 1, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 3,
        "kramers" -> False,
        "level" -> "D(1)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "Eg", "multiplicity" -> 1|>,
            <|"irrep" -> "T2g", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 2, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 3,
          "splits_first_order" -> <|
            "electric" -> {2},
            "electric-toroidal" -> {2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {1}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {1, 0, 2, 1, 3}|>,
          "electric-toroidal" -> <|"count" -> {0, 0, 1, 1, 1}|>,
          "magnetic" -> <|"count" -> {0, 1, 1, 1, 2}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 1, 0, 2, 1}|>
        |>,
        "series" -> <|
          "electric" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 1, 1}|>,
          "electric-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 0, 1, 1, 0, 1}|>,
          "magnetic" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 1, 0, 1}|>,
          "magnetic-toroidal" -> <|"denominator" -> {2, 4}, "numerator" -> {0, 1, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 5,
        "kramers" -> False,
        "level" -> "D(2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 2|>,
            <|"irrep" -> "Eg", "multiplicity" -> 2|>,
            <|"irrep" -> "T1g", "multiplicity" -> 1|>,
            <|"irrep" -> "T2g", "multiplicity" -> 2|>,
            <|"irrep" -> "A1u", "multiplicity" -> 1|>,
            <|"irrep" -> "T1u", "multiplicity" -> 1|>,
            <|"irrep" -> "T2u", "multiplicity" -> 2|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> <|"even" -> 0, "odd" -> 1|>,
          "g_matrix_rank" -> 3,
          "operator_span" -> 6,
          "splits_first_order" -> <|
            "electric" -> {0, 1, 2},
            "electric-toroidal" -> {0, 1, 2},
            "magnetic" -> {1, 2},
            "magnetic-toroidal" -> {1, 2}
          |>
        |>,
        "rows" -> <|
          "electric" -> <|"count" -> {2, 1, 4, 3, 7}|>,
          "electric-toroidal" -> <|"count" -> {1, 1, 2, 3, 4}|>,
          "magnetic" -> <|"count" -> {0, 2, 3, 4, 5}|>,
          "magnetic-toroidal" -> <|"count" -> {0, 2, 1, 5, 3}|>
        |>,
        "series" -> <|
          "electric" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 2, 1, 1, 1}
          |>,
          "electric-toroidal" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {1, 1, 1, 2, 2, 3, 2, 2, 1, 3, 2, 2, 1, 2}
          |>,
          "magnetic" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 2, 3, 2, 2, 1, 3, 2, 2, 2, 3, 1, 2}
          |>,
          "magnetic-toroidal" -> <|
            "denominator" -> {2, 12},
            "numerator" -> {0, 2, 1, 3, 2, 2, 2, 3, 1, 2, 2, 3, 2}
          |>
        |>
      |>
    }
  |>,
  "level_operators" -> {
    <|
      "corepresentation" -> "E",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Eg", "multiplicity" -> 1|>,
        <|"irrep" -> "A1u", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "T1",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Eg", "multiplicity" -> 1|>,
        <|"irrep" -> "T2g", "multiplicity" -> 1|>,
        <|"irrep" -> "T2u", "multiplicity" -> 1|>
      }
    |>,
    <|
      "corepresentation" -> "T2",
      "terms" -> {
        <|"irrep" -> "A1g", "multiplicity" -> 1|>,
        <|"irrep" -> "Eg", "multiplicity" -> 1|>,
        <|"irrep" -> "T2g", "multiplicity" -> 1|>,
        <|"irrep" -> "T2u", "multiplicity" -> 1|>
      }
    |>
  },
  "orbifold" -> <|
    "G" -> "rotation/Oh#/orbifold",
    "H" -> "rotation/Td#/orbifold",
    "images" -> <|
      "axial_even" -> "rotation/O#/orbifold",
      "axial_odd" -> "rotation/Oh#/orbifold",
      "polar_even" -> "rotation/Oh#/orbifold",
      "polar_odd" -> "rotation/Td#/orbifold"
    |>
  |>,
  "permutation_representations" -> "rotation/Oh#/permutation_representations",
  "representative" -> 1,
  "schema" -> "point-group-atlas/magnetic/group/1",
  "signs" -> {
    <|"class" -> "E", "elements" -> {0}, "sign" -> 1|>,
    <|"class" -> "C4", "elements" -> {1, 2, 3, 4, 5, 6}, "sign" -> -1|>,
    <|"class" -> "C3", "elements" -> {7, 8, 9, 10, 11, 12, 13, 14}, "sign" -> 1|>,
    <|"class" -> "C23", "elements" -> {15, 16, 17}, "sign" -> 1|>,
    <|"class" -> "C26", "elements" -> {18, 19, 20, 21, 22, 23}, "sign" -> -1|>,
    <|"class" -> "i", "elements" -> {24}, "sign" -> -1|>,
    <|"class" -> "S4", "elements" -> {25, 26, 27, 28, 29, 30}, "sign" -> 1|>,
    <|"class" -> "S6", "elements" -> {31, 32, 33, 34, 35, 36, 37, 38}, "sign" -> -1|>,
    <|"class" -> "sh", "elements" -> {39, 40, 41}, "sign" -> -1|>,
    <|"class" -> "sd", "elements" -> {42, 43, 44, 45, 46, 47}, "sign" -> 1|>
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
          "corepresentation" -> "A2",
          "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>}
        |>
      },
      "irrep" -> "A2g",
      "terms" -> {<|"corepresentation" -> "A2", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "E",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
          }
        |>
      },
      "irrep" -> "Eg",
      "terms" -> {<|"corepresentation" -> "E", "multiplicity" -> 1|>}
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
            <|"mu" -> 1, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 2|>}|>,
            <|"mu" -> 3, "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 3|>}|>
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
          "corepresentation" -> "A2",
          "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>}
        |>
      },
      "irrep" -> "A1u",
      "terms" -> {<|"corepresentation" -> "A2", "multiplicity" -> 1|>}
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
      "irrep" -> "A2u",
      "terms" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
    |>,
    <|
      "blocks" -> {
        <|
          "N" -> 1,
          "copy" -> 1,
          "corepresentation" -> "E",
          "partners" -> {
            <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
            <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
          }
        |>
      },
      "irrep" -> "Eu",
      "terms" -> {<|"corepresentation" -> "E", "multiplicity" -> 1|>}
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
      "irrep" -> "T1u",
      "terms" -> {<|"corepresentation" -> "T2", "multiplicity" -> 1|>}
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
      "irrep" -> "T2u",
      "terms" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>}
    |>
  },
  "subduction_basis" -> <|
    "enumerated" -> <|
      "J_max" -> 10,
      "J_min" -> 0,
      "block_count" -> 51,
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
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>, <|"e" -> -1, "m" -> 1|>}, "mu" -> 1|>,
            <|
              "components" -> {<|"m" -> -1, "q" -> {1, 1}|>, <|"m" -> 1, "q" -> {1, 1}|>},
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 3|>
          }
        |>,
        <|
          "J" -> 2,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 2|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 2|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 2,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -1|>, <|"e" -> 1, "m" -> 1|>}, "mu" -> 1|>,
            <|
              "components" -> {<|"m" -> -1, "q" -> {1, 1}|>, <|"m" -> 1, "q" -> {-1, 1}|>},
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|"components" -> {<|"e" -> 1, "m" -> -2|>, <|"e" -> -1, "m" -> 2|>}, "mu" -> 3|>
          }
        |>,
        <|
          "J" -> 3,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "m" -> -2|>, <|"e" -> -1, "m" -> 2|>}, "mu" -> 1|>
          }
        |>,
        <|
          "J" -> 3,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -3, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {5, 1}|>,
                <|"m" -> 1, "q" -> {-5, 1}|>,
                <|"m" -> 3, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -3|>,
                <|"e" -> 5, "m" -> -1|>,
                <|"e" -> 5, "m" -> 1|>,
                <|"e" -> -1, "m" -> 3|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"m" -> -2, "q" -> {1, 1}|>, <|"m" -> 2, "q" -> {1, 1}|>},
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 3,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -3|>,
                <|"e" -> -3, "m" -> -1|>,
                <|"e" -> 3, "m" -> 1|>,
                <|"e" -> -1, "m" -> 3|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -3, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {3, 1}|>,
                <|"m" -> 1, "q" -> {3, 1}|>,
                <|"m" -> 3, "q" -> {1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|"components" -> {<|"e" -> 1, "m" -> 0|>}, "mu" -> 3|>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "m" -> -4|>, <|"e" -> 14, "m" -> 0|>, <|"e" -> 1, "m" -> 4|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -4|>,
                <|"e" -> (-4 + -8 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -10, "m" -> 0|>,
                <|"e" -> (-4 + -8 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> 1, "m" -> 4|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -4|>,
                <|"e" -> (4 + 8 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -10, "m" -> 0|>,
                <|"e" -> (4 + 8 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> 1, "m" -> 4|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -3, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {7, 1}|>,
                <|"m" -> 1, "q" -> {7, 1}|>,
                <|"m" -> 3, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -3|>,
                <|"e" -> -7, "m" -> -1|>,
                <|"e" -> 7, "m" -> 1|>,
                <|"e" -> -1, "m" -> 3|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"m" -> -4, "q" -> {1, 1}|>, <|"m" -> 4, "q" -> {-1, 1}|>},
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 4,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -3|>,
                <|"e" -> -1, "m" -> -1|>,
                <|"e" -> -1, "m" -> 1|>,
                <|"e" -> 1, "m" -> 3|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -3, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {1, 1}|>,
                <|"m" -> 1, "q" -> {-1, 1}|>,
                <|"m" -> 3, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|"components" -> {<|"e" -> 1, "m" -> -2|>, <|"e" -> -1, "m" -> 2|>}, "mu" -> 3|>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -4|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -2|>,
                <|"e" -> (4 Exp[2 Pi I/12] + -2 Exp[2 Pi I 3/12]), "m" -> 2|>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 4|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -4|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -2|>,
                <|"e" -> (4 Exp[2 Pi I/12] + -2 Exp[2 Pi I 3/12]), "m" -> 2|>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 4|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -5, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {3, 1}|>,
                <|"m" -> -1, "q" -> {-14, 1}|>,
                <|"m" -> 1, "q" -> {14, 1}|>,
                <|"m" -> 3, "q" -> {-3, 1}|>,
                <|"m" -> 5, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -5|>,
                <|"e" -> -3, "m" -> -3|>,
                <|"e" -> -14, "m" -> -1|>,
                <|"e" -> -14, "m" -> 1|>,
                <|"e" -> -3, "m" -> 3|>,
                <|"e" -> 1, "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"m" -> -2, "q" -> {1, 1}|>, <|"m" -> 2, "q" -> {1, 1}|>},
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -5|>,
                <|"e" -> 15, "m" -> -1|>,
                <|"e" -> -15, "m" -> 1|>,
                <|"e" -> -1, "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -5, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {15, 1}|>,
                <|"m" -> 1, "q" -> {15, 1}|>,
                <|"m" -> 5, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"e" -> 5, "m" -> -4|>, <|"e" -> 54, "m" -> 0|>, <|"e" -> 5, "m" -> 4|>},
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 5,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -5|>,
                <|"e" -> -29, "m" -> -3|>,
                <|"e" -> -14, "m" -> -1|>,
                <|"e" -> 14, "m" -> 1|>,
                <|"e" -> 29, "m" -> 3|>,
                <|"e" -> -1, "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -5, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {29, 1}|>,
                <|"m" -> -1, "q" -> {-14, 1}|>,
                <|"m" -> 1, "q" -> {-14, 1}|>,
                <|"m" -> 3, "q" -> {29, 1}|>,
                <|"m" -> 5, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"e" -> -3, "m" -> -4|>, <|"e" -> 14, "m" -> 0|>, <|"e" -> -3, "m" -> 4|>},
              "mu" -> 3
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
              "components" -> {<|"e" -> 1, "m" -> -4|>, <|"e" -> -2, "m" -> 0|>, <|"e" -> 1, "m" -> 4|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "A2",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -6, "q" -> {1, 1}|>,
                <|"m" -> -2, "q" -> {-33, 1}|>,
                <|"m" -> 2, "q" -> {-33, 1}|>,
                <|"m" -> 6, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -6|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -4|>,
                <|"e" -> 15 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-56 Exp[2 Pi I/12] + 28 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> 15 Exp[2 Pi I/4], "m" -> 2|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> 4|>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 6|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -6|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -4|>,
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-56 Exp[2 Pi I/12] + 28 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> -15 Exp[2 Pi I/4], "m" -> 2|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> 4|>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 6|>
              },
              "mu" -> 2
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
                <|"m" -> -5, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {5, 1}|>,
                <|"m" -> -1, "q" -> {-6, 1}|>,
                <|"m" -> 1, "q" -> {-6, 1}|>,
                <|"m" -> 3, "q" -> {5, 1}|>,
                <|"m" -> 5, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -5|>,
                <|"e" -> 5, "m" -> -3|>,
                <|"e" -> 6, "m" -> -1|>,
                <|"e" -> -6, "m" -> 1|>,
                <|"e" -> -5, "m" -> 3|>,
                <|"e" -> 1, "m" -> 5|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"m" -> -4, "q" -> {1, 1}|>, <|"m" -> 4, "q" -> {-1, 1}|>},
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -5|>,
                <|"e" -> 11, "m" -> -1|>,
                <|"e" -> 11, "m" -> 1|>,
                <|"e" -> 1, "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -5, "q" -> {1, 1}|>,
                <|"m" -> -1, "q" -> {11, 1}|>,
                <|"m" -> 1, "q" -> {-11, 1}|>,
                <|"m" -> 5, "q" -> {-1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 3, "m" -> -6|>,
                <|"e" -> 55, "m" -> -2|>,
                <|"e" -> -55, "m" -> 2|>,
                <|"e" -> -3, "m" -> 6|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 6,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 3, "m" -> -5|>,
                <|"e" -> -17, "m" -> -3|>,
                <|"e" -> -18, "m" -> -1|>,
                <|"e" -> -18, "m" -> 1|>,
                <|"e" -> -17, "m" -> 3|>,
                <|"e" -> 3, "m" -> 5|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -5, "q" -> {3, 1}|>,
                <|"m" -> -3, "q" -> {17, 1}|>,
                <|"m" -> -1, "q" -> {-18, 1}|>,
                <|"m" -> 1, "q" -> {18, 1}|>,
                <|"m" -> 3, "q" -> {-17, 1}|>,
                <|"m" -> 5, "q" -> {-3, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -6|>,
                <|"e" -> 27, "m" -> -2|>,
                <|"e" -> -27, "m" -> 2|>,
                <|"e" -> 1, "m" -> 6|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -6|>,
                <|"e" -> 13, "m" -> -2|>,
                <|"e" -> -13, "m" -> 2|>,
                <|"e" -> -1, "m" -> 6|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -6|>,
                <|"e" -> (-4 + -8 Exp[2 Pi I/3]), "m" -> -4|>,
                <|"e" -> -11, "m" -> -2|>,
                <|"e" -> 11, "m" -> 2|>,
                <|"e" -> (4 + 8 Exp[2 Pi I/3]), "m" -> 4|>,
                <|"e" -> -1, "m" -> 6|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -6|>,
                <|"e" -> (4 + 8 Exp[2 Pi I/3]), "m" -> -4|>,
                <|"e" -> -11, "m" -> -2|>,
                <|"e" -> 11, "m" -> 2|>,
                <|"e" -> (-4 + -8 Exp[2 Pi I/3]), "m" -> 4|>,
                <|"e" -> -1, "m" -> 6|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {-26, 1}|>,
                <|"m" -> -1, "q" -> {39, 1}|>,
                <|"m" -> 1, "q" -> {-39, 1}|>,
                <|"m" -> 3, "q" -> {26, 1}|>,
                <|"m" -> 7, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -7|>,
                <|"e" -> 26, "m" -> -3|>,
                <|"e" -> 39, "m" -> -1|>,
                <|"e" -> 39, "m" -> 1|>,
                <|"e" -> 26, "m" -> 3|>,
                <|"e" -> -1, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -6, "q" -> {1, 1}|>,
                <|"m" -> -2, "q" -> {-65, 1}|>,
                <|"m" -> 2, "q" -> {-65, 1}|>,
                <|"m" -> 6, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -5, "q" -> {21, 1}|>,
                <|"m" -> -3, "q" -> {121, 1}|>,
                <|"m" -> -1, "q" -> {165, 1}|>,
                <|"m" -> 1, "q" -> {-165, 1}|>,
                <|"m" -> 3, "q" -> {-121, 1}|>,
                <|"m" -> 5, "q" -> {-21, 1}|>,
                <|"m" -> 7, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -7|>,
                <|"e" -> 21, "m" -> -5|>,
                <|"e" -> -121, "m" -> -3|>,
                <|"e" -> 165, "m" -> -1|>,
                <|"e" -> 165, "m" -> 1|>,
                <|"e" -> -121, "m" -> 3|>,
                <|"e" -> 21, "m" -> 5|>,
                <|"e" -> -1, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -6, "q" -> {5, 1}|>,
                <|"m" -> -2, "q" -> {11, 1}|>,
                <|"m" -> 2, "q" -> {11, 1}|>,
                <|"m" -> 6, "q" -> {5, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -7|>,
                <|"e" -> 14, "m" -> -3|>,
                <|"e" -> -49, "m" -> -1|>,
                <|"e" -> 49, "m" -> 1|>,
                <|"e" -> -14, "m" -> 3|>,
                <|"e" -> -1, "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {14, 1}|>,
                <|"m" -> -1, "q" -> {49, 1}|>,
                <|"m" -> 1, "q" -> {49, 1}|>,
                <|"m" -> 3, "q" -> {14, 1}|>,
                <|"m" -> 7, "q" -> {1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"e" -> 7, "m" -> -4|>, <|"e" -> 50, "m" -> 0|>, <|"e" -> 7, "m" -> 4|>},
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 7,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -7|>,
                <|"e" -> -107, "m" -> -5|>,
                <|"e" -> 121, "m" -> -3|>,
                <|"e" -> 165, "m" -> -1|>,
                <|"e" -> -165, "m" -> 1|>,
                <|"e" -> -121, "m" -> 3|>,
                <|"e" -> 107, "m" -> 5|>,
                <|"e" -> -1, "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -5, "q" -> {107, 1}|>,
                <|"m" -> -3, "q" -> {121, 1}|>,
                <|"m" -> -1, "q" -> {-165, 1}|>,
                <|"m" -> 1, "q" -> {-165, 1}|>,
                <|"m" -> 3, "q" -> {121, 1}|>,
                <|"m" -> 5, "q" -> {107, 1}|>,
                <|"m" -> 7, "q" -> {1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {<|"e" -> -25, "m" -> -4|>, <|"e" -> 66, "m" -> 0|>, <|"e" -> -25, "m" -> 4|>},
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> 28, "m" -> -4|>,
                <|"e" -> 198, "m" -> 0|>,
                <|"e" -> 28, "m" -> 4|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> -20, "m" -> -4|>,
                <|"e" -> (-64 + -128 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -90, "m" -> 0|>,
                <|"e" -> (-64 + -128 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> -20, "m" -> 4|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> -20, "m" -> -4|>,
                <|"e" -> (64 + 128 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -90, "m" -> 0|>,
                <|"e" -> (64 + 128 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> -20, "m" -> 4|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> (-64 + -128 Exp[2 Pi I/3]), "m" -> -6|>,
                <|"e" -> 364, "m" -> -4|>,
                <|"e" -> -858, "m" -> 0|>,
                <|"e" -> 364, "m" -> 4|>,
                <|"e" -> (-64 + -128 Exp[2 Pi I/3]), "m" -> 6|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> (64 + 128 Exp[2 Pi I/3]), "m" -> -6|>,
                <|"e" -> 364, "m" -> -4|>,
                <|"e" -> -858, "m" -> 0|>,
                <|"e" -> 364, "m" -> 4|>,
                <|"e" -> (64 + 128 Exp[2 Pi I/3]), "m" -> 6|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {-42, 1}|>,
                <|"m" -> -1, "q" -> {-55, 1}|>,
                <|"m" -> 1, "q" -> {-55, 1}|>,
                <|"m" -> 3, "q" -> {-42, 1}|>,
                <|"m" -> 7, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -7|>,
                <|"e" -> -42, "m" -> -3|>,
                <|"e" -> 55, "m" -> -1|>,
                <|"e" -> -55, "m" -> 1|>,
                <|"e" -> 42, "m" -> 3|>,
                <|"e" -> -1, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -8, "q" -> {3, 1}|>,
                <|"m" -> -4, "q" -> {-70, 1}|>,
                <|"m" -> 4, "q" -> {70, 1}|>,
                <|"m" -> 8, "q" -> {-3, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {5, 1}|>,
                <|"m" -> -5, "q" -> {19, 1}|>,
                <|"m" -> -3, "q" -> {-39, 1}|>,
                <|"m" -> -1, "q" -> {143, 1}|>,
                <|"m" -> 1, "q" -> {143, 1}|>,
                <|"m" -> 3, "q" -> {-39, 1}|>,
                <|"m" -> 5, "q" -> {19, 1}|>,
                <|"m" -> 7, "q" -> {5, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -7|>,
                <|"e" -> -19, "m" -> -5|>,
                <|"e" -> -39, "m" -> -3|>,
                <|"e" -> -143, "m" -> -1|>,
                <|"e" -> 143, "m" -> 1|>,
                <|"e" -> 39, "m" -> 3|>,
                <|"e" -> 19, "m" -> 5|>,
                <|"e" -> -5, "m" -> 7|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -8, "q" -> {1, 1}|>,
                <|"m" -> -4, "q" -> {78, 1}|>,
                <|"m" -> 4, "q" -> {-78, 1}|>,
                <|"m" -> 8, "q" -> {-1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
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
                <|"e" -> 1, "m" -> -7|>,
                <|"e" -> 14, "m" -> -3|>,
                <|"e" -> -15, "m" -> -1|>,
                <|"e" -> -15, "m" -> 1|>,
                <|"e" -> 14, "m" -> 3|>,
                <|"e" -> 1, "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {14, 1}|>,
                <|"m" -> -1, "q" -> {15, 1}|>,
                <|"m" -> 1, "q" -> {-15, 1}|>,
                <|"m" -> 3, "q" -> {-14, 1}|>,
                <|"m" -> 7, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -6|>,
                <|"e" -> 49, "m" -> -2|>,
                <|"e" -> -49, "m" -> 2|>,
                <|"e" -> -5, "m" -> 6|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 8,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -7|>,
                <|"e" -> -109, "m" -> -5|>,
                <|"e" -> -39, "m" -> -3|>,
                <|"e" -> 143, "m" -> -1|>,
                <|"e" -> 143, "m" -> 1|>,
                <|"e" -> -39, "m" -> 3|>,
                <|"e" -> -109, "m" -> 5|>,
                <|"e" -> 5, "m" -> 7|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -7, "q" -> {5, 1}|>,
                <|"m" -> -5, "q" -> {109, 1}|>,
                <|"m" -> -3, "q" -> {-39, 1}|>,
                <|"m" -> -1, "q" -> {-143, 1}|>,
                <|"m" -> 1, "q" -> {143, 1}|>,
                <|"m" -> 3, "q" -> {39, 1}|>,
                <|"m" -> 5, "q" -> {-109, 1}|>,
                <|"m" -> 7, "q" -> {-5, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -21, "m" -> -6|>,
                <|"e" -> 143, "m" -> -2|>,
                <|"e" -> -143, "m" -> 2|>,
                <|"e" -> 21, "m" -> 6|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "A1",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -6|>,
                <|"e" -> -3, "m" -> -2|>,
                <|"e" -> 3, "m" -> 2|>,
                <|"e" -> -1, "m" -> 6|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "A2",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -8, "q" -> {1, 1}|>,
                <|"m" -> -4, "q" -> {-34, 1}|>,
                <|"m" -> 4, "q" -> {34, 1}|>,
                <|"m" -> 8, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eu", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -8|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -6|>,
                <|"e" -> 14 Exp[2 Pi I/4], "m" -> -4|>,
                <|"e" -> (-52 Exp[2 Pi I/12] + 26 Exp[2 Pi I 3/12]), "m" -> -2|>,
                <|"e" -> (52 Exp[2 Pi I/12] + -26 Exp[2 Pi I 3/12]), "m" -> 2|>,
                <|"e" -> -14 Exp[2 Pi I/4], "m" -> 4|>,
                <|"e" -> (4 Exp[2 Pi I/12] + -2 Exp[2 Pi I 3/12]), "m" -> 6|>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 8|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -8|>,
                <|"e" -> (-4 Exp[2 Pi I/12] + 2 Exp[2 Pi I 3/12]), "m" -> -6|>,
                <|"e" -> -14 Exp[2 Pi I/4], "m" -> -4|>,
                <|"e" -> (-52 Exp[2 Pi I/12] + 26 Exp[2 Pi I 3/12]), "m" -> -2|>,
                <|"e" -> (52 Exp[2 Pi I/12] + -26 Exp[2 Pi I 3/12]), "m" -> 2|>,
                <|"e" -> 14 Exp[2 Pi I/4], "m" -> 4|>,
                <|"e" -> (4 Exp[2 Pi I/12] + -2 Exp[2 Pi I 3/12]), "m" -> 6|>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 8|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -5, "q" -> {-15, 1}|>,
                <|"m" -> -3, "q" -> {77, 1}|>,
                <|"m" -> -1, "q" -> {-165, 1}|>,
                <|"m" -> 1, "q" -> {165, 1}|>,
                <|"m" -> 3, "q" -> {-77, 1}|>,
                <|"m" -> 5, "q" -> {15, 1}|>,
                <|"m" -> 9, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -9|>,
                <|"e" -> -15, "m" -> -5|>,
                <|"e" -> -77, "m" -> -3|>,
                <|"e" -> -165, "m" -> -1|>,
                <|"e" -> -165, "m" -> 1|>,
                <|"e" -> -77, "m" -> 3|>,
                <|"e" -> -15, "m" -> 5|>,
                <|"e" -> 1, "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -6, "q" -> {1, 1}|>,
                <|"m" -> -2, "q" -> {63, 1}|>,
                <|"m" -> 2, "q" -> {63, 1}|>,
                <|"m" -> 6, "q" -> {1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2u", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -7, "q" -> {167, 1}|>,
                <|"m" -> -5, "q" -> {820, 1}|>,
                <|"m" -> -3, "q" -> {-1092, 1}|>,
                <|"m" -> -1, "q" -> {-2002, 1}|>,
                <|"m" -> 1, "q" -> {2002, 1}|>,
                <|"m" -> 3, "q" -> {1092, 1}|>,
                <|"m" -> 5, "q" -> {-820, 1}|>,
                <|"m" -> 7, "q" -> {-167, 1}|>,
                <|"m" -> 9, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -9|>,
                <|"e" -> -167, "m" -> -7|>,
                <|"e" -> 820, "m" -> -5|>,
                <|"e" -> 1092, "m" -> -3|>,
                <|"e" -> -2002, "m" -> -1|>,
                <|"e" -> -2002, "m" -> 1|>,
                <|"e" -> 1092, "m" -> 3|>,
                <|"e" -> 820, "m" -> 5|>,
                <|"e" -> -167, "m" -> 7|>,
                <|"e" -> 1, "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -6, "q" -> {21, 1}|>,
                <|"m" -> -2, "q" -> {-13, 1}|>,
                <|"m" -> 2, "q" -> {-13, 1}|>,
                <|"m" -> 6, "q" -> {21, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -9|>,
                <|"e" -> -102, "m" -> -3|>,
                <|"e" -> 153, "m" -> -1|>,
                <|"e" -> -153, "m" -> 1|>,
                <|"e" -> 102, "m" -> 3|>,
                <|"e" -> -1, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {102, 1}|>,
                <|"m" -> -1, "q" -> {153, 1}|>,
                <|"m" -> 1, "q" -> {153, 1}|>,
                <|"m" -> 3, "q" -> {102, 1}|>,
                <|"m" -> 9, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -9, "m" -> -8|>,
                <|"e" -> 612, "m" -> -4|>,
                <|"e" -> 2890, "m" -> 0|>,
                <|"e" -> 612, "m" -> 4|>,
                <|"e" -> -9, "m" -> 8|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 33, "m" -> -9|>,
                <|"e" -> 4195, "m" -> -7|>,
                <|"e" -> 38584, "m" -> -3|>,
                <|"e" -> 51194, "m" -> -1|>,
                <|"e" -> -51194, "m" -> 1|>,
                <|"e" -> -38584, "m" -> 3|>,
                <|"e" -> -4195, "m" -> 7|>,
                <|"e" -> -33, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {33, 1}|>,
                <|"m" -> -7, "q" -> {-4195, 1}|>,
                <|"m" -> -3, "q" -> {-38584, 1}|>,
                <|"m" -> -1, "q" -> {51194, 1}|>,
                <|"m" -> 1, "q" -> {51194, 1}|>,
                <|"m" -> 3, "q" -> {-38584, 1}|>,
                <|"m" -> 7, "q" -> {-4195, 1}|>,
                <|"m" -> 9, "q" -> {33, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 48, "m" -> -8|>,
                <|"e" -> 931, "m" -> -4|>,
                <|"e" -> -1430, "m" -> 0|>,
                <|"e" -> 931, "m" -> 4|>,
                <|"e" -> 48, "m" -> 8|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 9,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1u", "kappa" -> 3|>,
          "kappa" -> 3,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -9|>,
                <|"e" -> -41, "m" -> -7|>,
                <|"e" -> 292, "m" -> -5|>,
                <|"e" -> 364, "m" -> -3|>,
                <|"e" -> 286, "m" -> -1|>,
                <|"e" -> -286, "m" -> 1|>,
                <|"e" -> -364, "m" -> 3|>,
                <|"e" -> -292, "m" -> 5|>,
                <|"e" -> 41, "m" -> 7|>,
                <|"e" -> -1, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -7, "q" -> {41, 1}|>,
                <|"m" -> -5, "q" -> {292, 1}|>,
                <|"m" -> -3, "q" -> {-364, 1}|>,
                <|"m" -> -1, "q" -> {286, 1}|>,
                <|"m" -> 1, "q" -> {286, 1}|>,
                <|"m" -> 3, "q" -> {-364, 1}|>,
                <|"m" -> 5, "q" -> {292, 1}|>,
                <|"m" -> 7, "q" -> {41, 1}|>,
                <|"m" -> 9, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -8|>,
                <|"e" -> -84, "m" -> -4|>,
                <|"e" -> 286, "m" -> 0|>,
                <|"e" -> -84, "m" -> 4|>,
                <|"e" -> 5, "m" -> 8|>
              },
              "mu" -> 3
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
                <|"e" -> 1, "m" -> -8|>,
                <|"e" -> 12, "m" -> -4|>,
                <|"e" -> -26, "m" -> 0|>,
                <|"e" -> 12, "m" -> 4|>,
                <|"e" -> 1, "m" -> 8|>
              },
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "A2",
          "dim" -> 1,
          "from" -> <|"irrep" -> "A2g", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -10, "q" -> {1, 1}|>,
                <|"m" -> -6, "q" -> {-19, 1}|>,
                <|"m" -> -2, "q" -> {-494, 1}|>,
                <|"m" -> 2, "q" -> {-494, 1}|>,
                <|"m" -> 6, "q" -> {-19, 1}|>,
                <|"m" -> 10, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 1|>,
          "kappa" -> 1,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> Exp[2 Pi I/4], "m" -> -10|>,
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> -6|>,
                <|"e" -> (-160 Exp[2 Pi I/12] + 80 Exp[2 Pi I 3/12]), "m" -> -4|>,
                <|"e" -> 250 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-704 Exp[2 Pi I/12] + 352 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> 250 Exp[2 Pi I/4], "m" -> 2|>,
                <|"e" -> (-160 Exp[2 Pi I/12] + 80 Exp[2 Pi I 3/12]), "m" -> 4|>,
                <|"e" -> 5 Exp[2 Pi I/4], "m" -> 6|>,
                <|"e" -> Exp[2 Pi I/4], "m" -> 10|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> -10|>,
                <|"e" -> -5 Exp[2 Pi I/4], "m" -> -6|>,
                <|"e" -> (-160 Exp[2 Pi I/12] + 80 Exp[2 Pi I 3/12]), "m" -> -4|>,
                <|"e" -> -250 Exp[2 Pi I/4], "m" -> -2|>,
                <|"e" -> (-704 Exp[2 Pi I/12] + 352 Exp[2 Pi I 3/12]), "m" -> 0|>,
                <|"e" -> -250 Exp[2 Pi I/4], "m" -> 2|>,
                <|"e" -> (-160 Exp[2 Pi I/12] + 80 Exp[2 Pi I 3/12]), "m" -> 4|>,
                <|"e" -> -5 Exp[2 Pi I/4], "m" -> 6|>,
                <|"e" -> -1 Exp[2 Pi I/4], "m" -> 10|>
              },
              "mu" -> 2
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "E",
          "dim" -> 2,
          "from" -> <|"irrep" -> "Eg", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "m" -> -10|>,
                <|"e" -> -394, "m" -> -8|>,
                <|"e" -> (1581 + 3162 Exp[2 Pi I/3]), "m" -> -6|>,
                <|"e" -> 4488, "m" -> -4|>,
                <|"e" -> (-1326 + -2652 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -9724, "m" -> 0|>,
                <|"e" -> (-1326 + -2652 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> 4488, "m" -> 4|>,
                <|"e" -> (1581 + 3162 Exp[2 Pi I/3]), "m" -> 6|>,
                <|"e" -> -394, "m" -> 8|>,
                <|"e" -> (1 + 2 Exp[2 Pi I/3]), "m" -> 10|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "m" -> -10|>,
                <|"e" -> -394, "m" -> -8|>,
                <|"e" -> (-1581 + -3162 Exp[2 Pi I/3]), "m" -> -6|>,
                <|"e" -> 4488, "m" -> -4|>,
                <|"e" -> (1326 + 2652 Exp[2 Pi I/3]), "m" -> -2|>,
                <|"e" -> -9724, "m" -> 0|>,
                <|"e" -> (1326 + 2652 Exp[2 Pi I/3]), "m" -> 2|>,
                <|"e" -> 4488, "m" -> 4|>,
                <|"e" -> (-1581 + -3162 Exp[2 Pi I/3]), "m" -> 6|>,
                <|"e" -> -394, "m" -> 8|>,
                <|"e" -> (-1 + -2 Exp[2 Pi I/3]), "m" -> 10|>
              },
              "mu" -> 2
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
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -5, "q" -> {-27, 1}|>,
                <|"m" -> -3, "q" -> {39, 1}|>,
                <|"m" -> -1, "q" -> {-13, 1}|>,
                <|"m" -> 1, "q" -> {-13, 1}|>,
                <|"m" -> 3, "q" -> {39, 1}|>,
                <|"m" -> 5, "q" -> {-27, 1}|>,
                <|"m" -> 9, "q" -> {1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -1, "m" -> -9|>,
                <|"e" -> 27, "m" -> -5|>,
                <|"e" -> 39, "m" -> -3|>,
                <|"e" -> 13, "m" -> -1|>,
                <|"e" -> -13, "m" -> 1|>,
                <|"e" -> -39, "m" -> 3|>,
                <|"e" -> -27, "m" -> 5|>,
                <|"e" -> 1, "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -8, "q" -> {1, 1}|>,
                <|"m" -> -4, "q" -> {-66, 1}|>,
                <|"m" -> 4, "q" -> {66, 1}|>,
                <|"m" -> 8, "q" -> {-1, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "T1",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T1g", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {7, 1}|>,
                <|"m" -> -7, "q" -> {95, 1}|>,
                <|"m" -> -5, "q" -> {476, 1}|>,
                <|"m" -> -3, "q" -> {748, 1}|>,
                <|"m" -> -1, "q" -> {-1326, 1}|>,
                <|"m" -> 1, "q" -> {-1326, 1}|>,
                <|"m" -> 3, "q" -> {748, 1}|>,
                <|"m" -> 5, "q" -> {476, 1}|>,
                <|"m" -> 7, "q" -> {95, 1}|>,
                <|"m" -> 9, "q" -> {7, 1}|>
              },
              "factor" -> Exp[2 Pi I/4],
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"e" -> -7, "m" -> -9|>,
                <|"e" -> 95, "m" -> -7|>,
                <|"e" -> -476, "m" -> -5|>,
                <|"e" -> 748, "m" -> -3|>,
                <|"e" -> 1326, "m" -> -1|>,
                <|"e" -> -1326, "m" -> 1|>,
                <|"e" -> -748, "m" -> 3|>,
                <|"e" -> 476, "m" -> 5|>,
                <|"e" -> -95, "m" -> 7|>,
                <|"e" -> 7, "m" -> 9|>
              },
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"m" -> -8, "q" -> {11, 1}|>,
                <|"m" -> -4, "q" -> {34, 1}|>,
                <|"m" -> 4, "q" -> {-34, 1}|>,
                <|"m" -> 8, "q" -> {-11, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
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
                <|"e" -> 1, "m" -> -9|>,
                <|"e" -> -114, "m" -> -3|>,
                <|"e" -> -95, "m" -> -1|>,
                <|"e" -> -95, "m" -> 1|>,
                <|"e" -> -114, "m" -> 3|>,
                <|"e" -> 1, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {1, 1}|>,
                <|"m" -> -3, "q" -> {114, 1}|>,
                <|"m" -> -1, "q" -> {-95, 1}|>,
                <|"m" -> 1, "q" -> {95, 1}|>,
                <|"m" -> 3, "q" -> {-114, 1}|>,
                <|"m" -> 9, "q" -> {-1, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> -13, "m" -> -10|>,
                <|"e" -> 513, "m" -> -6|>,
                <|"e" -> 2622, "m" -> -2|>,
                <|"e" -> -2622, "m" -> 2|>,
                <|"e" -> -513, "m" -> 6|>,
                <|"e" -> 13, "m" -> 10|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 2|>,
          "kappa" -> 2,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 91, "m" -> -9|>,
                <|"e" -> 2399, "m" -> -7|>,
                <|"e" -> -5576, "m" -> -3|>,
                <|"e" -> 22542, "m" -> -1|>,
                <|"e" -> 22542, "m" -> 1|>,
                <|"e" -> -5576, "m" -> 3|>,
                <|"e" -> 2399, "m" -> 7|>,
                <|"e" -> 91, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {91, 1}|>,
                <|"m" -> -7, "q" -> {-2399, 1}|>,
                <|"m" -> -3, "q" -> {5576, 1}|>,
                <|"m" -> -1, "q" -> {22542, 1}|>,
                <|"m" -> 1, "q" -> {-22542, 1}|>,
                <|"m" -> 3, "q" -> {-5576, 1}|>,
                <|"m" -> 7, "q" -> {2399, 1}|>,
                <|"m" -> 9, "q" -> {-91, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 19, "m" -> -10|>,
                <|"e" -> 2941, "m" -> -6|>,
                <|"e" -> -3094, "m" -> -2|>,
                <|"e" -> 3094, "m" -> 2|>,
                <|"e" -> -2941, "m" -> 6|>,
                <|"e" -> -19, "m" -> 10|>
              },
              "mu" -> 3
            |>
          }
        |>,
        <|
          "J" -> 10,
          "corepresentation" -> "T2",
          "dim" -> 3,
          "from" -> <|"irrep" -> "T2g", "kappa" -> 3|>,
          "kappa" -> 3,
          "vectors" -> {
            <|
              "components" -> {
                <|"e" -> 5, "m" -> -9|>,
                <|"e" -> -35, "m" -> -7|>,
                <|"e" -> 132, "m" -> -5|>,
                <|"e" -> 20, "m" -> -3|>,
                <|"e" -> 390, "m" -> -1|>,
                <|"e" -> 390, "m" -> 1|>,
                <|"e" -> 20, "m" -> 3|>,
                <|"e" -> 132, "m" -> 5|>,
                <|"e" -> -35, "m" -> 7|>,
                <|"e" -> 5, "m" -> 9|>
              },
              "mu" -> 1
            |>,
            <|
              "components" -> {
                <|"m" -> -9, "q" -> {5, 1}|>,
                <|"m" -> -7, "q" -> {35, 1}|>,
                <|"m" -> -5, "q" -> {132, 1}|>,
                <|"m" -> -3, "q" -> {-20, 1}|>,
                <|"m" -> -1, "q" -> {390, 1}|>,
                <|"m" -> 1, "q" -> {-390, 1}|>,
                <|"m" -> 3, "q" -> {20, 1}|>,
                <|"m" -> 5, "q" -> {-132, 1}|>,
                <|"m" -> 7, "q" -> {-35, 1}|>,
                <|"m" -> 9, "q" -> {-5, 1}|>
              },
              "factor" -> -1 Exp[2 Pi I/4],
              "mu" -> 2
            |>,
            <|
              "components" -> {
                <|"e" -> 1, "m" -> -10|>,
                <|"e" -> -5, "m" -> -6|>,
                <|"e" -> 650, "m" -> -2|>,
                <|"e" -> -650, "m" -> 2|>,
                <|"e" -> 5, "m" -> 6|>,
                <|"e" -> -1, "m" -> 10|>
              },
              "mu" -> 3
            |>
          }
        |>
      },
      "vector_count" -> 121
    |>,
    "from" -> "rotation/Oh#/subduction_basis",
    "full_set" -> "rotation/Oh#/subduction_basis/full_set",
    "status" -> "split"
  |>,
  "subduction_corepresentations" -> <|
    "J_max" -> 6,
    "g" -> {
      <|"A1" -> 1, "A2" -> 0, "E" -> 0, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 0, "T1" -> 1, "T2" -> 0|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 1, "T1" -> 0, "T2" -> 1|>,
      <|"A1" -> 0, "A2" -> 1, "E" -> 0, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 1, "A2" -> 0, "E" -> 1, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 1, "T1" -> 2, "T2" -> 1|>,
      <|"A1" -> 1, "A2" -> 1, "E" -> 1, "T1" -> 1, "T2" -> 2|>
    },
    "u" -> {
      <|"A1" -> 0, "A2" -> 1, "E" -> 0, "T1" -> 0, "T2" -> 0|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 0, "T1" -> 0, "T2" -> 1|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 1, "T1" -> 1, "T2" -> 0|>,
      <|"A1" -> 1, "A2" -> 0, "E" -> 0, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 0, "A2" -> 1, "E" -> 1, "T1" -> 1, "T2" -> 1|>,
      <|"A1" -> 0, "A2" -> 0, "E" -> 1, "T1" -> 1, "T2" -> 2|>,
      <|"A1" -> 1, "A2" -> 1, "E" -> 1, "T1" -> 2, "T2" -> 1|>
    }
  |>,
  "subduction_o3" -> "rotation/Td#/subduction_o3",
  "subgroup_lattice" -> <|
    "lattice" -> "rotation/Oh#/subgroup_lattice",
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
        "record" -> "magnetic/C2-C1#",
        "symbol" -> "C_2(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n03",
        "record" -> "magnetic/S2-C1#",
        "symbol" -> "S_2(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n04",
        "record" -> "magnetic/C1v-C1#",
        "symbol" -> "C_1v(C_1)",
        "unitary" -> <|"member" -> 0, "node" -> "n00"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n05",
        "record" -> "rotation/C1v#",
        "symbol" -> "C_1v"
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n06",
        "record" -> "rotation/C3#",
        "symbol" -> "C_3"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n07",
        "record" -> "magnetic/C4-C2#",
        "symbol" -> "C_4(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n08",
        "record" -> "rotation/D2#",
        "symbol" -> "D_2"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n09",
        "record" -> "magnetic/D2-C2#",
        "symbol" -> "D_2(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n10",
        "record" -> "magnetic/C2h-C2#",
        "symbol" -> "C_2h(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n11",
        "record" -> "rotation/S4#",
        "symbol" -> "S_4"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n12",
        "record" -> "magnetic/C2v-C2#",
        "symbol" -> "C_2v(C_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n01"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n13",
        "record" -> "rotation/C2v#",
        "symbol" -> "C_2v"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n14",
        "record" -> "magnetic/C2h-C1v#",
        "symbol" -> "C_2h(C_1v)",
        "unitary" -> <|"member" -> 0, "node" -> "n05"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n15",
        "record" -> "magnetic/C2v-C1v#",
        "symbol" -> "C_2v(C_1v)",
        "unitary" -> <|"member" -> 4, "node" -> "n05"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n16",
        "record" -> "magnetic/D3-C3#",
        "symbol" -> "D_3(C_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n06"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n17",
        "record" -> "magnetic/S6-C3#",
        "symbol" -> "S_6(C_3)",
        "unitary" -> <|"member" -> 0, "node" -> "n06"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n18",
        "record" -> "rotation/C3v#",
        "symbol" -> "C_3v"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n19",
        "record" -> "magnetic/D4-D2#",
        "symbol" -> "D_4(D_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n08"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n20",
        "record" -> "magnetic/C4h-S4#",
        "symbol" -> "C_4h(S_4)",
        "unitary" -> <|"member" -> 0, "node" -> "n11"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n21",
        "record" -> "magnetic/C4v-C2v#",
        "symbol" -> "C_4v(C_2v)",
        "unitary" -> <|"member" -> 0, "node" -> "n13"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n22",
        "record" -> "magnetic/D2h-D2#",
        "symbol" -> "D_2h(D_2)",
        "unitary" -> <|"member" -> 0, "node" -> "n08"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n23",
        "record" -> "rotation/D2d#",
        "symbol" -> "D_2d"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n24",
        "record" -> "magnetic/D2h-C2v#",
        "symbol" -> "D_2h(C_2v)",
        "unitary" -> <|"member" -> 0, "node" -> "n13"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n25",
        "record" -> "magnetic/D2d-S4#",
        "symbol" -> "D_2d(S_4)",
        "unitary" -> <|"member" -> 0, "node" -> "n11"|>
      |>,
      <|"magnetic_type" -> "I", "node" -> "n26", "record" -> "rotation/T#", "symbol" -> "T"|>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n27",
        "record" -> "magnetic/D3d-C3v#",
        "symbol" -> "D_3d(C_3v)",
        "unitary" -> <|"member" -> 0, "node" -> "n18"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n28",
        "record" -> "magnetic/D4h-D2d#",
        "symbol" -> "D_4h(D_2d)",
        "unitary" -> <|"member" -> 0, "node" -> "n23"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n29",
        "record" -> "magnetic/O-T#",
        "symbol" -> "O(T)",
        "unitary" -> <|"member" -> 0, "node" -> "n26"|>
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n30",
        "record" -> "magnetic/Th-T#",
        "symbol" -> "T_h(T)",
        "unitary" -> <|"member" -> 0, "node" -> "n26"|>
      |>,
      <|
        "magnetic_type" -> "I",
        "node" -> "n31",
        "record" -> "rotation/Td#",
        "symbol" -> "T_d"
      |>,
      <|
        "magnetic_type" -> "III",
        "node" -> "n32",
        "record" -> "magnetic/Oh-Td#",
        "symbol" -> "O_h(T_d)",
        "unitary" -> <|"member" -> 0, "node" -> "n31"|>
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
      "antisymmetrized_square" -> {},
      "corepresentation" -> "A2",
      "symmetrized_cube" -> {<|"corepresentation" -> "A2", "multiplicity" -> 1|>},
      "symmetrized_square" -> {<|"corepresentation" -> "A1", "multiplicity" -> 1|>}
    |>,
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "A2", "multiplicity" -> 1|>},
      "corepresentation" -> "E",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "A2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "E", "multiplicity" -> 1|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "E", "multiplicity" -> 1|>
      }
    |>,
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>},
      "corepresentation" -> "T1",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "A2", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T1", "multiplicity" -> 2|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "E", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>
      }
    |>,
    <|
      "antisymmetrized_square" -> {<|"corepresentation" -> "T1", "multiplicity" -> 1|>},
      "corepresentation" -> "T2",
      "symmetrized_cube" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 2|>
      },
      "symmetrized_square" -> {
        <|"corepresentation" -> "A1", "multiplicity" -> 1|>,
        <|"corepresentation" -> "E", "multiplicity" -> 1|>,
        <|"corepresentation" -> "T2", "multiplicity" -> 1|>
      }
    |>
  },
  "unitary_irreps" -> "rotation/Td#/character_table/irreps",
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 3, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 2, "2,1" -> 0, "2,2" -> 3, "3,1" -> 2|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 0, "2,1" -> 0, "2,2" -> 3, "3,1" -> 0|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 3, "3,1" -> 0|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "A1",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1}|>,
        "polar_odd" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 1, "2,1" -> 0, "2,2" -> 3, "3,1" -> 1|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 0, "1,3" -> 2, "2,1" -> 0, "2,2" -> 3, "3,1" -> 2|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 1, "1,3" -> 0, "2,1" -> 0, "2,2" -> 3, "3,1" -> 0|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 1, "2,2" -> 3, "3,1" -> 0|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "A2",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1}|>,
        "polar_odd" -> <|"denominator" -> {2, 3, 4}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 1, "1,3" -> 4, "2,1" -> 0, "2,2" -> 7, "3,1" -> 4|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 1, "1,3" -> 5, "2,1" -> 1, "2,2" -> 7, "3,1" -> 5|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 2, "2,1" -> 1, "2,2" -> 7, "3,1" -> 2|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 1, "2,1" -> 2, "2,2" -> 7, "3,1" -> 1|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "E",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 0, 0, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 0, 1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 4, 6}, "numerator" -> {1, 0, 1, 0, 1, 0, 0, 0, 0, 1}|>,
        "polar_odd" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 7, "2,1" -> 2, "2,2" -> 12, "3,1" -> 7|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 3, "1,3" -> 9, "2,1" -> 3, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 3, "2,1" -> 5, "2,2" -> 12, "3,1" -> 3|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "T1",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 0, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 7, "2,1" -> 2, "2,2" -> 12, "3,1" -> 7|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 3, "1,3" -> 9, "2,1" -> 3, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 3, "2,1" -> 5, "2,2" -> 12, "3,1" -> 3|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "T2",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 0, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 2, "1,2" -> 3, "1,3" -> 7, "2,1" -> 2, "2,2" -> 12, "3,1" -> 7|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 3, "1,3" -> 9, "2,1" -> 3, "2,2" -> 12, "3,1" -> 9|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 5, "1,3" -> 4, "2,1" -> 3, "2,2" -> 12, "3,1" -> 4|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 3, "2,1" -> 5, "2,2" -> 12, "3,1" -> 3|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(1)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 2}, "numerator" -> {1, 0, 0, 1}|>,
        "axial_odd" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 1, 1}|>,
        "polar_even" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {1, 0, 1, 1}|>,
        "polar_odd" -> <|"denominator" -> {1, 2, 2}, "numerator" -> {1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 9, "1,3" -> 18, "2,1" -> 7, "2,2" -> 27, "3,1" -> 18|>,
          "vectors" -> {"axial_odd", "polar_even"}
        |>,
        <|
          "counts" -> <|"1,1" -> 7, "1,2" -> 9, "1,3" -> 21, "2,1" -> 9, "2,2" -> 27, "3,1" -> 21|>,
          "vectors" -> {"axial_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 4, "1,2" -> 12, "1,3" -> 13, "2,1" -> 9, "2,2" -> 27, "3,1" -> 13|>,
          "vectors" -> {"polar_odd", "axial_odd"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 7, "1,3" -> 11, "2,1" -> 12, "2,2" -> 27, "3,1" -> 11|>,
          "vectors" -> {"polar_even", "polar_odd"}
        |>
      },
      "level" -> "D(2)",
      "series" -> <|
        "axial_even" -> <|"denominator" -> {2, 2, 4}, "numerator" -> {2, 1, 2, 2, 1, 2}|>,
        "axial_odd" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {2, 2, 2, 2, 3, 1, 2, 2, 3, 2, 2, 1, 1}
        |>,
        "polar_even" -> <|
          "denominator" -> {2, 2, 12},
          "numerator" -> {2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 2, 1, 1, 1}
        |>,
        "polar_odd" -> <|"denominator" -> {1, 2, 4}, "numerator" -> {2, 0, 2, 1}|>
      |>
    |>
  }
|>;
