(* 2D9d (2D_9d): data/json/2D9d.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 24,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "E",
        "centralizer_order" -> 72,
        "display" -> "E",
        "element_order" -> 1,
        "id" -> "E",
        "inverse_class" -> "E",
        "label" -> "E",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {0, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "E",
        "centralizer_order" -> 72,
        "display" -> "\\bar{E}",
        "element_order" -> 2,
        "id" -> "bE",
        "inverse_class" -> "bE",
        "label" -> "bar E",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {1, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C9",
        "centralizer_order" -> 36,
        "display" -> "2C_{9}",
        "element_order" -> 18,
        "id" -> "C9",
        "inverse_class" -> "C9",
        "label" -> "2C_9",
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "C3"|>,
        "size" -> 2,
        "su2_turn" -> {1, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C9",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{C}_{9}",
        "element_order" -> 9,
        "id" -> "bC9",
        "inverse_class" -> "bC9",
        "label" -> "bar 2C_9",
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "bC3"|>,
        "size" -> 2,
        "su2_turn" -> {10, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C92",
        "centralizer_order" -> 36,
        "display" -> "2C_{9}^{2}",
        "element_order" -> 9,
        "id" -> "C92",
        "inverse_class" -> "C92",
        "label" -> "2C_9^2",
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "bC3"|>,
        "size" -> 2,
        "su2_turn" -> {2, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C92",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{C}_{9}^{2}",
        "element_order" -> 18,
        "id" -> "bC92",
        "inverse_class" -> "bC92",
        "label" -> "bar 2C_9^2",
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "C3"|>,
        "size" -> 2,
        "su2_turn" -> {11, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C3",
        "centralizer_order" -> 36,
        "display" -> "2C_{3}",
        "element_order" -> 6,
        "id" -> "C3",
        "inverse_class" -> "C3",
        "label" -> "2C_3",
        "power_map" -> "bC3",
        "power_maps" -> <|"2" -> "bC3", "3" -> "bE"|>,
        "size" -> 2,
        "su2_turn" -> {1, 3}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C3",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{C}_{3}",
        "element_order" -> 3,
        "id" -> "bC3",
        "inverse_class" -> "bC3",
        "label" -> "bar 2C_3",
        "power_map" -> "bC3",
        "power_maps" -> <|"2" -> "bC3", "3" -> "E"|>,
        "size" -> 2,
        "su2_turn" -> {4, 3}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C94",
        "centralizer_order" -> 36,
        "display" -> "2C_{9}^{4}",
        "element_order" -> 9,
        "id" -> "C94",
        "inverse_class" -> "C94",
        "label" -> "2C_9^4",
        "power_map" -> "bC9",
        "power_maps" -> <|"2" -> "bC9", "3" -> "bC3"|>,
        "size" -> 2,
        "su2_turn" -> {4, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C94",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{C}_{9}^{4}",
        "element_order" -> 18,
        "id" -> "bC94",
        "inverse_class" -> "bC94",
        "label" -> "bar 2C_9^4",
        "power_map" -> "bC9",
        "power_maps" -> <|"2" -> "bC9", "3" -> "C3"|>,
        "size" -> 2,
        "su2_turn" -> {13, 9}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C2",
        "centralizer_order" -> 8,
        "display" -> "9C_{2}",
        "element_order" -> 4,
        "id" -> "C2",
        "inverse_class" -> "bC2",
        "label" -> "9C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "bC2"|>,
        "size" -> 9,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C2",
        "centralizer_order" -> 8,
        "display" -> "9\\bar{C}_{2}",
        "element_order" -> 4,
        "id" -> "bC2",
        "inverse_class" -> "C2",
        "label" -> "bar 9C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "C2"|>,
        "size" -> 9,
        "su2_turn" -> {3, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "i",
        "centralizer_order" -> 72,
        "display" -> "i",
        "element_order" -> 2,
        "id" -> "i",
        "inverse_class" -> "i",
        "label" -> "i",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {0, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "i",
        "centralizer_order" -> 72,
        "display" -> "\\bar{i}",
        "element_order" -> 2,
        "id" -> "bi",
        "inverse_class" -> "bi",
        "label" -> "bar i",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "3" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {1, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S18",
        "centralizer_order" -> 36,
        "display" -> "2S_{18}",
        "element_order" -> 18,
        "id" -> "S18",
        "inverse_class" -> "S18",
        "label" -> "2S_18",
        "power_map" -> "bC9",
        "power_maps" -> <|"2" -> "bC9", "3" -> "bS6"|>,
        "size" -> 2,
        "su2_turn" -> {14, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S18",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{18}",
        "element_order" -> 18,
        "id" -> "bS18",
        "inverse_class" -> "bS18",
        "label" -> "bar 2S_18",
        "power_map" -> "bC9",
        "power_maps" -> <|"2" -> "bC9", "3" -> "S6"|>,
        "size" -> 2,
        "su2_turn" -> {5, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S6",
        "centralizer_order" -> 36,
        "display" -> "2S_{6}",
        "element_order" -> 6,
        "id" -> "S6",
        "inverse_class" -> "S6",
        "label" -> "2S_6",
        "power_map" -> "bC3",
        "power_maps" -> <|"2" -> "bC3", "3" -> "bi"|>,
        "size" -> 2,
        "su2_turn" -> {5, 3}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S6",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{6}",
        "element_order" -> 6,
        "id" -> "bS6",
        "inverse_class" -> "bS6",
        "label" -> "bar 2S_6",
        "power_map" -> "bC3",
        "power_maps" -> <|"2" -> "bC3", "3" -> "i"|>,
        "size" -> 2,
        "su2_turn" -> {2, 3}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S185",
        "centralizer_order" -> 36,
        "display" -> "2S_{18}^{5}",
        "element_order" -> 18,
        "id" -> "S185",
        "inverse_class" -> "S185",
        "label" -> "2S_18^5",
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "bS6"|>,
        "size" -> 2,
        "su2_turn" -> {16, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S185",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{18}^{5}",
        "element_order" -> 18,
        "id" -> "bS185",
        "inverse_class" -> "bS185",
        "label" -> "bar 2S_18^5",
        "power_map" -> "C94",
        "power_maps" -> <|"2" -> "C94", "3" -> "S6"|>,
        "size" -> 2,
        "su2_turn" -> {7, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S187",
        "centralizer_order" -> 36,
        "display" -> "2S_{18}^{7}",
        "element_order" -> 18,
        "id" -> "S187",
        "inverse_class" -> "S187",
        "label" -> "2S_18^7",
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "S6"|>,
        "size" -> 2,
        "su2_turn" -> {17, 9}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S187",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{18}^{7}",
        "element_order" -> 18,
        "id" -> "bS187",
        "inverse_class" -> "bS187",
        "label" -> "bar 2S_18^7",
        "power_map" -> "C92",
        "power_maps" -> <|"2" -> "C92", "3" -> "bS6"|>,
        "size" -> 2,
        "su2_turn" -> {8, 9}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "sd",
        "centralizer_order" -> 8,
        "display" -> "9\\sigma_{d}",
        "element_order" -> 4,
        "id" -> "sd",
        "inverse_class" -> "bsd",
        "label" -> "9sigma_d",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "bsd"|>,
        "size" -> 9,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "sd",
        "centralizer_order" -> 8,
        "display" -> "9\\bar{\\sigma}_{d}",
        "element_order" -> 4,
        "id" -> "bsd",
        "inverse_class" -> "sd",
        "label" -> "bar 9sigma_d",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "sd"|>,
        "size" -> 9,
        "su2_turn" -> {3, 2}
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          1,
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          0,
          0,
          2,
          -2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          1,
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1/2,g}",
        "frobenius_schur" -> -1,
        "id" -> "E1hg",
        "image" -> "2D_9",
        "kernel" -> "n02",
        "label" -> "E_1/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 1,
            "twoM" -> {-1, 1}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1/2,g",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {2, -2, 1, -1, -1, 1, -2, 2, -1, 1, 0, 0, 2, -2, -1, 1, -2, 2, -1, 1, 1, -1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3/2,g}",
        "frobenius_schur" -> -1,
        "id" -> "E3hg",
        "image" -> "2D_3",
        "kernel" -> "n09",
        "label" -> "E_3/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 3,
            "twoM" -> {-3, 3}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3/2,g",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          1,
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          0,
          0,
          2,
          -2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          1,
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{5/2,g}",
        "frobenius_schur" -> -1,
        "id" -> "E5hg",
        "image" -> "2D_9",
        "kernel" -> "n02",
        "label" -> "E_5/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 5,
            "twoM" -> {-5, 5}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_5/2,g",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          1,
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          0,
          0,
          2,
          -2,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          1,
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{7/2,g}",
        "frobenius_schur" -> -1,
        "id" -> "E7hg",
        "image" -> "2D_9",
        "kernel" -> "n02",
        "label" -> "E_7/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 7,
            "twoM" -> {-7, 7}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_7/2,g",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4]
        },
        "conjugate_of" -> "2E9hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{9/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E9hg",
        "image" -> "C_4",
        "kernel" -> "n17",
        "label" -> "1E_9/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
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
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_9/2,g",
        "pair_label" -> "1E_9/2,g 2E_9/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4]
        },
        "conjugate_of" -> "1E9hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{9/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E9hg",
        "image" -> "C_4",
        "kernel" -> "n17",
        "label" -> "2E_9/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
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
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_9/2,g",
        "pair_label" -> "1E_9/2,g 2E_9/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          1,
          -1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          0,
          0,
          -2,
          2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          -1,
          1,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1/2,u}",
        "frobenius_schur" -> -1,
        "id" -> "E1hu",
        "image" -> "2D_9",
        "kernel" -> "n03",
        "label" -> "E_1/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "-1",
            "twoJ" -> 1,
            "twoM" -> {-1, 1}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1/2,u",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {2, -2, 1, -1, -1, 1, -2, 2, -1, 1, 0, 0, -2, 2, 1, -1, 2, -2, 1, -1, -1, 1, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3/2,u}",
        "frobenius_schur" -> -1,
        "id" -> "E3hu",
        "image" -> "2D_3",
        "kernel" -> "n10",
        "label" -> "E_3/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "-1",
            "twoJ" -> 3,
            "twoM" -> {-3, 3}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3/2,u",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          1,
          -1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          0,
          0,
          -2,
          2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          -1,
          1,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{5/2,u}",
        "frobenius_schur" -> -1,
        "id" -> "E5hu",
        "image" -> "2D_9",
        "kernel" -> "n03",
        "label" -> "E_5/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "-1",
            "twoJ" -> 5,
            "twoM" -> {-5, 5}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_5/2,u",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          1,
          -1,
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          0,
          0,
          -2,
          2,
          (-1 Exp[2 Pi I 4/9] + -1 Exp[2 Pi I 5/9]),
          (Exp[2 Pi I 4/9] + Exp[2 Pi I 5/9]),
          -1,
          1,
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + Exp[2 Pi I 4/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 4/9]),
          (Exp[2 Pi I/9] + -1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]),
          (-1 Exp[2 Pi I/9] + Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]),
          0,
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{7/2,u}",
        "frobenius_schur" -> -1,
        "id" -> "E7hu",
        "image" -> "2D_9",
        "kernel" -> "n03",
        "label" -> "E_7/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "-1",
            "twoJ" -> 7,
            "twoM" -> {-7, 7}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_7/2,u",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4]
        },
        "conjugate_of" -> "2E9hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{9/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E9hu",
        "image" -> "C_4",
        "kernel" -> "n18",
        "label" -> "1E_9/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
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
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_9/2,u",
        "pair_label" -> "1E_9/2,u 2E_9/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          -1,
          1,
          1,
          -1,
          -1,
          1,
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4]
        },
        "conjugate_of" -> "1E9hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{9/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E9hu",
        "image" -> "C_4",
        "kernel" -> "n18",
        "label" -> "2E_9/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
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
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_9/2,u",
        "pair_label" -> "1E_9/2,u 2E_9/2,u",
        "spinor" -> True
      |>
    },
    "vector_irreps" -> "rotation/D9d#/character_table/irreps"
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "E3g",
      "E4g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "1E9hg",
      "2E9hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "1E9hu",
      "2E9hu"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1g",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "E2g",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E2g",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E2g",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E2g",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E3g",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E3g",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E3g",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "E3g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "E3g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "E3g",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E3g",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E3g",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E3g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "E3g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "E4g",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E4g",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "E4g",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "E4g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "a" -> "E4g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "a" -> "E4g",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> -1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E4g",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E4g",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "E4g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "a" -> "E4g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "a" -> "A1u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "a" -> "A1u",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "A1u",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "A1u",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "A1u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "a" -> "A1u",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "A1u",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "A1u",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "A1u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A2u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E9hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E1u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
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
        "a" -> "E1u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E1u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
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
        "a" -> "E2u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E2u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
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
        "a" -> "E2u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "E2u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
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
        "a" -> "E3u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "E3u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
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
        "a" -> "E3u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "E3u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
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
        "a" -> "E4u",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hu",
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
            "c" -> "2E9hu",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hu",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "a" -> "E4u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hu",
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
        "a" -> "E4u",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "1E9hg",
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
            "c" -> "2E9hg",
            "kappa" -> 1,
            "partners" -> {
              <|
                "mu" -> 1,
                "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>, <|"e" -> 1, "i" -> 2, "k" -> 2|>}
              |>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3hg",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "a" -> "E4u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hg",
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
        "a" -> "E1hg",
        "b" -> "E1hg",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E1g",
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
        "a" -> "E1hg",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E1hg",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E1hg",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E1hg",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E1hg",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E1hg",
        "b" -> "E1hu",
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
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "E1hg",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "E3hg",
        "b" -> "E3hg",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E3g",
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
        "a" -> "E3hg",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E3hg",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E3hg",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E3hg",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E3hu",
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
            "c" -> "E3u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "E3hg",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "E3hg",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "E5hg",
        "b" -> "E5hg",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E4g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "E5hg",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "E5hg",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E5hu",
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
            "c" -> "E4u",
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
        "a" -> "E5hg",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "E5hg",
        "b" -> "1E9hu",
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
        "a" -> "E5hg",
        "b" -> "2E9hu",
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
        "a" -> "E7hg",
        "b" -> "E7hg",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "E7hg",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "E7hg",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "E7hg",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1u",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "E7hg",
        "b" -> "E7hu",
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
        "a" -> "E7hg",
        "b" -> "1E9hu",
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
        "a" -> "E7hg",
        "b" -> "2E9hu",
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
        "a" -> "1E9hg",
        "b" -> "1E9hg",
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
        "a" -> "1E9hg",
        "b" -> "2E9hg",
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
        "a" -> "1E9hg",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "1E9hg",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "1E9hg",
        "b" -> "E5hu",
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
        "a" -> "1E9hg",
        "b" -> "E7hu",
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
        "a" -> "1E9hg",
        "b" -> "1E9hu",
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
        "a" -> "1E9hg",
        "b" -> "2E9hu",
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
        "a" -> "2E9hg",
        "b" -> "2E9hg",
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
        "a" -> "2E9hg",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4u",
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
        "a" -> "2E9hg",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3u",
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
        "a" -> "2E9hg",
        "b" -> "E5hu",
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
        "a" -> "2E9hg",
        "b" -> "E7hu",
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
        "a" -> "2E9hg",
        "b" -> "1E9hu",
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
        "a" -> "2E9hg",
        "b" -> "2E9hu",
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
        "a" -> "E1hu",
        "b" -> "E1hu",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E1g",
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
        "a" -> "E1hu",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E1hu",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E1hu",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E1hu",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E1hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E3hu",
        "b" -> "E3hu",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E3g",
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
        "a" -> "E3hu",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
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
        "a" -> "E3hu",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hu",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E3hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3g",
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
        "a" -> "E5hu",
        "b" -> "E5hu",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E4g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hu",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hu",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "E5hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2g",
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
        "a" -> "E7hu",
        "b" -> "E7hu",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1g",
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
            "c" -> "A2g",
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
            "c" -> "E2g",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hu",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "E7hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1g",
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
        "a" -> "1E9hu",
        "b" -> "1E9hu",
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
        "a" -> "1E9hu",
        "b" -> "2E9hu",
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
        "a" -> "2E9hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "A2g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>
    },
    "vector_products" -> "rotation/D9d#/clebsch_gordan/products"
  |>,
  "elements" -> <|
    "count" -> 72,
    "ebar_index" -> 1,
    "identity_index" -> 0,
    "items" -> {
      <|
        "bar" -> 0,
        "base" -> 0,
        "class_id" -> "E",
        "class_label" -> "E",
        "euler_sign" -> 1,
        "index" -> 0,
        "inverse" -> 0,
        "matrix" -> {{1, 0}, {0, 1}},
        "order" -> 1,
        "parity" -> 1,
        "su2_turn" -> {0, 1},
        "symbol" -> "E"
      |>,
      <|
        "bar" -> 1,
        "base" -> 0,
        "class_id" -> "bE",
        "class_label" -> "bar E",
        "euler_sign" -> -1,
        "index" -> 1,
        "inverse" -> 1,
        "matrix" -> {{-1, 0}, {0, -1}},
        "order" -> 2,
        "parity" -> 1,
        "su2_turn" -> {1, 1},
        "symbol" -> "bar E"
      |>,
      <|
        "bar" -> 0,
        "base" -> 1,
        "class_id" -> "C9",
        "class_label" -> "2C_9",
        "euler_sign" -> 1,
        "index" -> 2,
        "inverse" -> 4,
        "matrix" -> {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {1, 9},
        "symbol" -> "C_9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 1,
        "class_id" -> "bC9",
        "class_label" -> "bar 2C_9",
        "euler_sign" -> -1,
        "index" -> 3,
        "inverse" -> 5,
        "matrix" -> {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {10, 9},
        "symbol" -> "bar C_9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 2,
        "class_id" -> "C9",
        "class_label" -> "2C_9",
        "euler_sign" -> 1,
        "index" -> 4,
        "inverse" -> 2,
        "matrix" -> {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {17, 9},
        "symbol" -> "C_9^8"
      |>,
      <|
        "bar" -> 1,
        "base" -> 2,
        "class_id" -> "bC9",
        "class_label" -> "bar 2C_9",
        "euler_sign" -> -1,
        "index" -> 5,
        "inverse" -> 3,
        "matrix" -> {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {8, 9},
        "symbol" -> "bar C_9^8"
      |>,
      <|
        "bar" -> 0,
        "base" -> 3,
        "class_id" -> "C92",
        "class_label" -> "2C_9^2",
        "euler_sign" -> 1,
        "index" -> 6,
        "inverse" -> 8,
        "matrix" -> {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {2, 9},
        "symbol" -> "C_9^2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 3,
        "class_id" -> "bC92",
        "class_label" -> "bar 2C_9^2",
        "euler_sign" -> -1,
        "index" -> 7,
        "inverse" -> 9,
        "matrix" -> {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {11, 9},
        "symbol" -> "bar C_9^2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 4,
        "class_id" -> "C92",
        "class_label" -> "2C_9^2",
        "euler_sign" -> 1,
        "index" -> 8,
        "inverse" -> 6,
        "matrix" -> {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {16, 9},
        "symbol" -> "C_9^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 4,
        "class_id" -> "bC92",
        "class_label" -> "bar 2C_9^2",
        "euler_sign" -> -1,
        "index" -> 9,
        "inverse" -> 7,
        "matrix" -> {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {7, 9},
        "symbol" -> "bar C_9^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 5,
        "class_id" -> "C3",
        "class_label" -> "2C_3",
        "euler_sign" -> 1,
        "index" -> 10,
        "inverse" -> 12,
        "matrix" -> {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
        "order" -> 6,
        "parity" -> 1,
        "su2_turn" -> {1, 3},
        "symbol" -> "C_3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 5,
        "class_id" -> "bC3",
        "class_label" -> "bar 2C_3",
        "euler_sign" -> -1,
        "index" -> 11,
        "inverse" -> 13,
        "matrix" -> {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
        "order" -> 3,
        "parity" -> 1,
        "su2_turn" -> {4, 3},
        "symbol" -> "bar C_3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 6,
        "class_id" -> "C3",
        "class_label" -> "2C_3",
        "euler_sign" -> 1,
        "index" -> 12,
        "inverse" -> 10,
        "matrix" -> {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
        "order" -> 6,
        "parity" -> 1,
        "su2_turn" -> {5, 3},
        "symbol" -> "C_3^2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 6,
        "class_id" -> "bC3",
        "class_label" -> "bar 2C_3",
        "euler_sign" -> -1,
        "index" -> 13,
        "inverse" -> 11,
        "matrix" -> {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
        "order" -> 3,
        "parity" -> 1,
        "su2_turn" -> {2, 3},
        "symbol" -> "bar C_3^2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 7,
        "class_id" -> "C94",
        "class_label" -> "2C_9^4",
        "euler_sign" -> 1,
        "index" -> 14,
        "inverse" -> 16,
        "matrix" -> {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {4, 9},
        "symbol" -> "C_9^4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 7,
        "class_id" -> "bC94",
        "class_label" -> "bar 2C_9^4",
        "euler_sign" -> -1,
        "index" -> 15,
        "inverse" -> 17,
        "matrix" -> {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {13, 9},
        "symbol" -> "bar C_9^4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 8,
        "class_id" -> "C94",
        "class_label" -> "2C_9^4",
        "euler_sign" -> 1,
        "index" -> 16,
        "inverse" -> 14,
        "matrix" -> {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
        "order" -> 9,
        "parity" -> 1,
        "su2_turn" -> {14, 9},
        "symbol" -> "C_9^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 8,
        "class_id" -> "bC94",
        "class_label" -> "bar 2C_9^4",
        "euler_sign" -> -1,
        "index" -> 17,
        "inverse" -> 15,
        "matrix" -> {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
        "order" -> 18,
        "parity" -> 1,
        "su2_turn" -> {5, 9},
        "symbol" -> "bar C_9^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 9,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> -1,
        "index" -> 18,
        "inverse" -> 19,
        "matrix" -> {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 9,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> 1,
        "index" -> 19,
        "inverse" -> 18,
        "matrix" -> {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 10,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> -1,
        "index" -> 20,
        "inverse" -> 21,
        "matrix" -> {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> 1,
        "index" -> 21,
        "inverse" -> 20,
        "matrix" -> {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 11,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> 1,
        "index" -> 22,
        "inverse" -> 23,
        "matrix" -> {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 11,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> -1,
        "index" -> 23,
        "inverse" -> 22,
        "matrix" -> {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 12,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> -1,
        "index" -> 24,
        "inverse" -> 25,
        "matrix" -> {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> 1,
        "index" -> 25,
        "inverse" -> 24,
        "matrix" -> {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> 1,
        "index" -> 26,
        "inverse" -> 27,
        "matrix" -> {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 13,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> -1,
        "index" -> 27,
        "inverse" -> 26,
        "matrix" -> {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 14,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> -1,
        "index" -> 28,
        "inverse" -> 29,
        "matrix" -> {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 14,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> 1,
        "index" -> 29,
        "inverse" -> 28,
        "matrix" -> {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 15,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> 1,
        "index" -> 30,
        "inverse" -> 31,
        "matrix" -> {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> -1,
        "index" -> 31,
        "inverse" -> 30,
        "matrix" -> {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> -1,
        "index" -> 32,
        "inverse" -> 33,
        "matrix" -> {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 16,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> 1,
        "index" -> 33,
        "inverse" -> 32,
        "matrix" -> {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 17,
        "class_id" -> "C2",
        "class_label" -> "9C_2",
        "euler_sign" -> 1,
        "index" -> 34,
        "inverse" -> 35,
        "matrix" -> {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 17,
        "class_id" -> "bC2",
        "class_label" -> "bar 9C_2",
        "euler_sign" -> -1,
        "index" -> 35,
        "inverse" -> 34,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 18,
        "class_id" -> "i",
        "class_label" -> "i",
        "euler_sign" -> 1,
        "index" -> 36,
        "inverse" -> 36,
        "matrix" -> {{1, 0}, {0, 1}},
        "order" -> 2,
        "parity" -> -1,
        "su2_turn" -> {0, 1},
        "symbol" -> "i"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "bi",
        "class_label" -> "bar i",
        "euler_sign" -> -1,
        "index" -> 37,
        "inverse" -> 37,
        "matrix" -> {{-1, 0}, {0, -1}},
        "order" -> 2,
        "parity" -> -1,
        "su2_turn" -> {1, 1},
        "symbol" -> "bar i"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "S18",
        "class_label" -> "2S_18",
        "euler_sign" -> 1,
        "index" -> 38,
        "inverse" -> 40,
        "matrix" -> {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {14, 9},
        "symbol" -> "S_18"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "bS18",
        "class_label" -> "bar 2S_18",
        "euler_sign" -> -1,
        "index" -> 39,
        "inverse" -> 41,
        "matrix" -> {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {5, 9},
        "symbol" -> "bar S_18"
      |>,
      <|
        "bar" -> 0,
        "base" -> 20,
        "class_id" -> "S18",
        "class_label" -> "2S_18",
        "euler_sign" -> 1,
        "index" -> 40,
        "inverse" -> 38,
        "matrix" -> {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {4, 9},
        "symbol" -> "S_18^17"
      |>,
      <|
        "bar" -> 1,
        "base" -> 20,
        "class_id" -> "bS18",
        "class_label" -> "bar 2S_18",
        "euler_sign" -> -1,
        "index" -> 41,
        "inverse" -> 39,
        "matrix" -> {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {13, 9},
        "symbol" -> "bar S_18^17"
      |>,
      <|
        "bar" -> 0,
        "base" -> 21,
        "class_id" -> "S6",
        "class_label" -> "2S_6",
        "euler_sign" -> 1,
        "index" -> 42,
        "inverse" -> 44,
        "matrix" -> {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
        "order" -> 6,
        "parity" -> -1,
        "su2_turn" -> {5, 3},
        "symbol" -> "S_6"
      |>,
      <|
        "bar" -> 1,
        "base" -> 21,
        "class_id" -> "bS6",
        "class_label" -> "bar 2S_6",
        "euler_sign" -> -1,
        "index" -> 43,
        "inverse" -> 45,
        "matrix" -> {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
        "order" -> 6,
        "parity" -> -1,
        "su2_turn" -> {2, 3},
        "symbol" -> "bar S_6"
      |>,
      <|
        "bar" -> 0,
        "base" -> 22,
        "class_id" -> "S6",
        "class_label" -> "2S_6",
        "euler_sign" -> 1,
        "index" -> 44,
        "inverse" -> 42,
        "matrix" -> {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
        "order" -> 6,
        "parity" -> -1,
        "su2_turn" -> {1, 3},
        "symbol" -> "S_6^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 22,
        "class_id" -> "bS6",
        "class_label" -> "bar 2S_6",
        "euler_sign" -> -1,
        "index" -> 45,
        "inverse" -> 43,
        "matrix" -> {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
        "order" -> 6,
        "parity" -> -1,
        "su2_turn" -> {4, 3},
        "symbol" -> "bar S_6^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 23,
        "class_id" -> "S185",
        "class_label" -> "2S_18^5",
        "euler_sign" -> 1,
        "index" -> 46,
        "inverse" -> 48,
        "matrix" -> {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {16, 9},
        "symbol" -> "S_18^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 23,
        "class_id" -> "bS185",
        "class_label" -> "bar 2S_18^5",
        "euler_sign" -> -1,
        "index" -> 47,
        "inverse" -> 49,
        "matrix" -> {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {7, 9},
        "symbol" -> "bar S_18^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 24,
        "class_id" -> "S185",
        "class_label" -> "2S_18^5",
        "euler_sign" -> 1,
        "index" -> 48,
        "inverse" -> 46,
        "matrix" -> {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {2, 9},
        "symbol" -> "S_18^13"
      |>,
      <|
        "bar" -> 1,
        "base" -> 24,
        "class_id" -> "bS185",
        "class_label" -> "bar 2S_18^5",
        "euler_sign" -> -1,
        "index" -> 49,
        "inverse" -> 47,
        "matrix" -> {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {11, 9},
        "symbol" -> "bar S_18^13"
      |>,
      <|
        "bar" -> 0,
        "base" -> 25,
        "class_id" -> "S187",
        "class_label" -> "2S_18^7",
        "euler_sign" -> 1,
        "index" -> 50,
        "inverse" -> 52,
        "matrix" -> {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {17, 9},
        "symbol" -> "S_18^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 25,
        "class_id" -> "bS187",
        "class_label" -> "bar 2S_18^7",
        "euler_sign" -> -1,
        "index" -> 51,
        "inverse" -> 53,
        "matrix" -> {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {8, 9},
        "symbol" -> "bar S_18^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 26,
        "class_id" -> "S187",
        "class_label" -> "2S_18^7",
        "euler_sign" -> 1,
        "index" -> 52,
        "inverse" -> 50,
        "matrix" -> {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {1, 9},
        "symbol" -> "S_18^11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 26,
        "class_id" -> "bS187",
        "class_label" -> "bar 2S_18^7",
        "euler_sign" -> -1,
        "index" -> 53,
        "inverse" -> 51,
        "matrix" -> {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
        "order" -> 18,
        "parity" -> -1,
        "su2_turn" -> {10, 9},
        "symbol" -> "bar S_18^11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 27,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> -1,
        "index" -> 54,
        "inverse" -> 55,
        "matrix" -> {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 27,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> 1,
        "index" -> 55,
        "inverse" -> 54,
        "matrix" -> {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 28,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> 1,
        "index" -> 56,
        "inverse" -> 57,
        "matrix" -> {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 28,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> -1,
        "index" -> 57,
        "inverse" -> 56,
        "matrix" -> {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 29,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> -1,
        "index" -> 58,
        "inverse" -> 59,
        "matrix" -> {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 29,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> 1,
        "index" -> 59,
        "inverse" -> 58,
        "matrix" -> {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 30,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> 1,
        "index" -> 60,
        "inverse" -> 61,
        "matrix" -> {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 30,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> -1,
        "index" -> 61,
        "inverse" -> 60,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 31,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> -1,
        "index" -> 62,
        "inverse" -> 63,
        "matrix" -> {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 31,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> 1,
        "index" -> 63,
        "inverse" -> 62,
        "matrix" -> {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 32,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> -1,
        "index" -> 64,
        "inverse" -> 65,
        "matrix" -> {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 32,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> 1,
        "index" -> 65,
        "inverse" -> 64,
        "matrix" -> {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 33,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> 1,
        "index" -> 66,
        "inverse" -> 67,
        "matrix" -> {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 33,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> -1,
        "index" -> 67,
        "inverse" -> 66,
        "matrix" -> {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 34,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> -1,
        "index" -> 68,
        "inverse" -> 69,
        "matrix" -> {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 34,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> 1,
        "index" -> 69,
        "inverse" -> 68,
        "matrix" -> {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 35,
        "class_id" -> "sd",
        "class_label" -> "9sigma_d",
        "euler_sign" -> 1,
        "index" -> 70,
        "inverse" -> 71,
        "matrix" -> {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 35,
        "class_id" -> "bsd",
        "class_label" -> "bar 9sigma_d",
        "euler_sign" -> -1,
        "index" -> 71,
        "inverse" -> 70,
        "matrix" -> {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>
    },
    "multiplication_table" -> {
      {
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47,
        48,
        49,
        50,
        51,
        52,
        53,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71
      },
      {
        1,
        0,
        3,
        2,
        5,
        4,
        7,
        6,
        9,
        8,
        11,
        10,
        13,
        12,
        15,
        14,
        17,
        16,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
        41,
        40,
        43,
        42,
        45,
        44,
        47,
        46,
        49,
        48,
        51,
        50,
        53,
        52,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70
      },
      {
        2,
        3,
        6,
        7,
        0,
        1,
        10,
        11,
        4,
        5,
        14,
        15,
        8,
        9,
        17,
        16,
        12,
        13,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        52,
        53,
        42,
        43,
        39,
        38,
        46,
        47,
        40,
        41,
        50,
        51,
        44,
        45,
        36,
        37,
        48,
        49,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68
      },
      {
        3,
        2,
        7,
        6,
        1,
        0,
        11,
        10,
        5,
        4,
        15,
        14,
        9,
        8,
        16,
        17,
        13,
        12,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        53,
        52,
        43,
        42,
        38,
        39,
        47,
        46,
        41,
        40,
        51,
        50,
        45,
        44,
        37,
        36,
        49,
        48,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69
      },
      {
        4,
        5,
        0,
        1,
        8,
        9,
        2,
        3,
        12,
        13,
        6,
        7,
        16,
        17,
        10,
        11,
        15,
        14,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        50,
        51,
        41,
        40,
        44,
        45,
        38,
        39,
        48,
        49,
        42,
        43,
        52,
        53,
        46,
        47,
        36,
        37,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54
      },
      {
        5,
        4,
        1,
        0,
        9,
        8,
        3,
        2,
        13,
        12,
        7,
        6,
        17,
        16,
        11,
        10,
        14,
        15,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        51,
        50,
        40,
        41,
        45,
        44,
        39,
        38,
        49,
        48,
        43,
        42,
        53,
        52,
        47,
        46,
        37,
        36,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55
      },
      {
        6,
        7,
        10,
        11,
        2,
        3,
        14,
        15,
        0,
        1,
        17,
        16,
        4,
        5,
        13,
        12,
        8,
        9,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        48,
        49,
        46,
        47,
        43,
        42,
        50,
        51,
        39,
        38,
        36,
        37,
        40,
        41,
        52,
        53,
        44,
        45,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67
      },
      {
        7,
        6,
        11,
        10,
        3,
        2,
        15,
        14,
        1,
        0,
        16,
        17,
        5,
        4,
        12,
        13,
        9,
        8,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        49,
        48,
        47,
        46,
        42,
        43,
        51,
        50,
        38,
        39,
        37,
        36,
        41,
        40,
        53,
        52,
        45,
        44,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66
      },
      {
        8,
        9,
        4,
        5,
        12,
        13,
        0,
        1,
        16,
        17,
        2,
        3,
        15,
        14,
        6,
        7,
        11,
        10,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        46,
        47,
        45,
        44,
        48,
        49,
        41,
        40,
        52,
        53,
        38,
        39,
        36,
        37,
        42,
        43,
        50,
        51,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57
      },
      {
        9,
        8,
        5,
        4,
        13,
        12,
        1,
        0,
        17,
        16,
        3,
        2,
        14,
        15,
        7,
        6,
        10,
        11,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        47,
        46,
        44,
        45,
        49,
        48,
        40,
        41,
        53,
        52,
        39,
        38,
        37,
        36,
        43,
        42,
        51,
        50,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56
      },
      {
        10,
        11,
        14,
        15,
        6,
        7,
        17,
        16,
        2,
        3,
        13,
        12,
        0,
        1,
        9,
        8,
        4,
        5,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        44,
        45,
        50,
        51,
        47,
        46,
        36,
        37,
        43,
        42,
        52,
        53,
        39,
        38,
        48,
        49,
        40,
        41,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64
      },
      {
        11,
        10,
        15,
        14,
        7,
        6,
        16,
        17,
        3,
        2,
        12,
        13,
        1,
        0,
        8,
        9,
        5,
        4,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        45,
        44,
        51,
        50,
        46,
        47,
        37,
        36,
        42,
        43,
        53,
        52,
        38,
        39,
        49,
        48,
        41,
        40,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65
      },
      {
        12,
        13,
        8,
        9,
        16,
        17,
        4,
        5,
        15,
        14,
        0,
        1,
        11,
        10,
        2,
        3,
        7,
        6,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        42,
        43,
        49,
        48,
        52,
        53,
        45,
        44,
        36,
        37,
        41,
        40,
        50,
        51,
        38,
        39,
        46,
        47,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58
      },
      {
        13,
        12,
        9,
        8,
        17,
        16,
        5,
        4,
        14,
        15,
        1,
        0,
        10,
        11,
        3,
        2,
        6,
        7,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        43,
        42,
        48,
        49,
        53,
        52,
        44,
        45,
        37,
        36,
        40,
        41,
        51,
        50,
        39,
        38,
        47,
        46,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59
      },
      {
        14,
        15,
        17,
        16,
        10,
        11,
        13,
        12,
        6,
        7,
        9,
        8,
        2,
        3,
        5,
        4,
        0,
        1,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        40,
        41,
        36,
        37,
        51,
        50,
        52,
        53,
        47,
        46,
        48,
        49,
        43,
        42,
        44,
        45,
        39,
        38,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63
      },
      {
        15,
        14,
        16,
        17,
        11,
        10,
        12,
        13,
        7,
        6,
        8,
        9,
        3,
        2,
        4,
        5,
        1,
        0,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        41,
        40,
        37,
        36,
        50,
        51,
        53,
        52,
        46,
        47,
        49,
        48,
        42,
        43,
        45,
        44,
        38,
        39,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62
      },
      {
        16,
        17,
        12,
        13,
        15,
        14,
        8,
        9,
        11,
        10,
        4,
        5,
        7,
        6,
        0,
        1,
        3,
        2,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        38,
        39,
        53,
        52,
        36,
        37,
        49,
        48,
        50,
        51,
        45,
        44,
        46,
        47,
        41,
        40,
        42,
        43,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61
      },
      {
        17,
        16,
        13,
        12,
        14,
        15,
        9,
        8,
        10,
        11,
        5,
        4,
        6,
        7,
        1,
        0,
        2,
        3,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        39,
        38,
        52,
        53,
        37,
        36,
        48,
        49,
        51,
        50,
        44,
        45,
        47,
        46,
        40,
        41,
        43,
        42,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60
      },
      {
        18,
        19,
        21,
        20,
        35,
        34,
        22,
        23,
        32,
        33,
        25,
        24,
        31,
        30,
        26,
        27,
        28,
        29,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        62,
        63,
        54,
        55,
        70,
        71,
        57,
        56,
        69,
        68,
        58,
        59,
        66,
        67,
        61,
        60,
        65,
        64,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40
      },
      {
        19,
        18,
        20,
        21,
        34,
        35,
        23,
        22,
        33,
        32,
        24,
        25,
        30,
        31,
        27,
        26,
        29,
        28,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        63,
        62,
        55,
        54,
        71,
        70,
        56,
        57,
        68,
        69,
        59,
        58,
        67,
        66,
        60,
        61,
        64,
        65,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41
      },
      {
        20,
        21,
        23,
        22,
        19,
        18,
        24,
        25,
        34,
        35,
        27,
        26,
        33,
        32,
        28,
        29,
        30,
        31,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        64,
        65,
        56,
        57,
        54,
        55,
        59,
        58,
        71,
        70,
        60,
        61,
        68,
        69,
        63,
        62,
        67,
        66,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45
      },
      {
        21,
        20,
        22,
        23,
        18,
        19,
        25,
        24,
        35,
        34,
        26,
        27,
        32,
        33,
        29,
        28,
        31,
        30,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        65,
        64,
        57,
        56,
        55,
        54,
        58,
        59,
        70,
        71,
        61,
        60,
        69,
        68,
        62,
        63,
        66,
        67,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44
      },
      {
        22,
        23,
        25,
        24,
        21,
        20,
        26,
        27,
        18,
        19,
        29,
        28,
        35,
        34,
        30,
        31,
        32,
        33,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        66,
        67,
        58,
        59,
        56,
        57,
        61,
        60,
        55,
        54,
        62,
        63,
        70,
        71,
        65,
        64,
        69,
        68,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48
      },
      {
        23,
        22,
        24,
        25,
        20,
        21,
        27,
        26,
        19,
        18,
        28,
        29,
        34,
        35,
        31,
        30,
        33,
        32,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        67,
        66,
        59,
        58,
        57,
        56,
        60,
        61,
        54,
        55,
        63,
        62,
        71,
        70,
        64,
        65,
        68,
        69,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49
      },
      {
        24,
        25,
        27,
        26,
        23,
        22,
        28,
        29,
        20,
        21,
        31,
        30,
        19,
        18,
        32,
        33,
        34,
        35,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        68,
        69,
        60,
        61,
        58,
        59,
        63,
        62,
        57,
        56,
        64,
        65,
        54,
        55,
        67,
        66,
        71,
        70,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53
      },
      {
        25,
        24,
        26,
        27,
        22,
        23,
        29,
        28,
        21,
        20,
        30,
        31,
        18,
        19,
        33,
        32,
        35,
        34,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        69,
        68,
        61,
        60,
        59,
        58,
        62,
        63,
        56,
        57,
        65,
        64,
        55,
        54,
        66,
        67,
        70,
        71,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52
      },
      {
        26,
        27,
        29,
        28,
        25,
        24,
        30,
        31,
        22,
        23,
        33,
        32,
        21,
        20,
        34,
        35,
        18,
        19,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        70,
        71,
        62,
        63,
        60,
        61,
        65,
        64,
        59,
        58,
        66,
        67,
        56,
        57,
        69,
        68,
        55,
        54,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36
      },
      {
        27,
        26,
        28,
        29,
        24,
        25,
        31,
        30,
        23,
        22,
        32,
        33,
        20,
        21,
        35,
        34,
        19,
        18,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        71,
        70,
        63,
        62,
        61,
        60,
        64,
        65,
        58,
        59,
        67,
        66,
        57,
        56,
        68,
        69,
        54,
        55,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37
      },
      {
        28,
        29,
        31,
        30,
        27,
        26,
        32,
        33,
        24,
        25,
        35,
        34,
        23,
        22,
        18,
        19,
        20,
        21,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        54,
        55,
        64,
        65,
        62,
        63,
        67,
        66,
        61,
        60,
        68,
        69,
        58,
        59,
        71,
        70,
        57,
        56,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51
      },
      {
        29,
        28,
        30,
        31,
        26,
        27,
        33,
        32,
        25,
        24,
        34,
        35,
        22,
        23,
        19,
        18,
        21,
        20,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        55,
        54,
        65,
        64,
        63,
        62,
        66,
        67,
        60,
        61,
        69,
        68,
        59,
        58,
        70,
        71,
        56,
        57,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50
      },
      {
        30,
        31,
        33,
        32,
        29,
        28,
        34,
        35,
        26,
        27,
        19,
        18,
        25,
        24,
        20,
        21,
        22,
        23,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        56,
        57,
        66,
        67,
        64,
        65,
        69,
        68,
        63,
        62,
        70,
        71,
        60,
        61,
        55,
        54,
        59,
        58,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46
      },
      {
        31,
        30,
        32,
        33,
        28,
        29,
        35,
        34,
        27,
        26,
        18,
        19,
        24,
        25,
        21,
        20,
        23,
        22,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        57,
        56,
        67,
        66,
        65,
        64,
        68,
        69,
        62,
        63,
        71,
        70,
        61,
        60,
        54,
        55,
        58,
        59,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47
      },
      {
        32,
        33,
        35,
        34,
        31,
        30,
        18,
        19,
        28,
        29,
        21,
        20,
        27,
        26,
        22,
        23,
        24,
        25,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        58,
        59,
        68,
        69,
        66,
        67,
        71,
        70,
        65,
        64,
        54,
        55,
        62,
        63,
        57,
        56,
        61,
        60,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43
      },
      {
        33,
        32,
        34,
        35,
        30,
        31,
        19,
        18,
        29,
        28,
        20,
        21,
        26,
        27,
        23,
        22,
        25,
        24,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        59,
        58,
        69,
        68,
        67,
        66,
        70,
        71,
        64,
        65,
        55,
        54,
        63,
        62,
        56,
        57,
        60,
        61,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42
      },
      {
        34,
        35,
        19,
        18,
        33,
        32,
        20,
        21,
        30,
        31,
        23,
        22,
        29,
        28,
        24,
        25,
        26,
        27,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        60,
        61,
        70,
        71,
        68,
        69,
        55,
        54,
        67,
        66,
        56,
        57,
        64,
        65,
        59,
        58,
        63,
        62,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38
      },
      {
        35,
        34,
        18,
        19,
        32,
        33,
        21,
        20,
        31,
        30,
        22,
        23,
        28,
        29,
        25,
        24,
        27,
        26,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        61,
        60,
        71,
        70,
        69,
        68,
        54,
        55,
        66,
        67,
        57,
        56,
        65,
        64,
        58,
        59,
        62,
        63,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39
      },
      {
        36,
        37,
        52,
        53,
        50,
        51,
        48,
        49,
        46,
        47,
        44,
        45,
        42,
        43,
        40,
        41,
        38,
        39,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        0,
        1,
        16,
        17,
        14,
        15,
        12,
        13,
        10,
        11,
        8,
        9,
        6,
        7,
        4,
        5,
        2,
        3,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27
      },
      {
        37,
        36,
        53,
        52,
        51,
        50,
        49,
        48,
        47,
        46,
        45,
        44,
        43,
        42,
        41,
        40,
        39,
        38,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        1,
        0,
        17,
        16,
        15,
        14,
        13,
        12,
        11,
        10,
        9,
        8,
        7,
        6,
        5,
        4,
        3,
        2,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26
      },
      {
        38,
        39,
        42,
        43,
        41,
        40,
        46,
        47,
        45,
        44,
        50,
        51,
        49,
        48,
        36,
        37,
        53,
        52,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        16,
        17,
        3,
        2,
        0,
        1,
        7,
        6,
        4,
        5,
        11,
        10,
        8,
        9,
        15,
        14,
        12,
        13,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35
      },
      {
        39,
        38,
        43,
        42,
        40,
        41,
        47,
        46,
        44,
        45,
        51,
        50,
        48,
        49,
        37,
        36,
        52,
        53,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        17,
        16,
        2,
        3,
        1,
        0,
        6,
        7,
        5,
        4,
        10,
        11,
        9,
        8,
        14,
        15,
        13,
        12,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34
      },
      {
        40,
        41,
        39,
        38,
        44,
        45,
        43,
        42,
        48,
        49,
        47,
        46,
        52,
        53,
        51,
        50,
        36,
        37,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        14,
        15,
        0,
        1,
        5,
        4,
        2,
        3,
        9,
        8,
        6,
        7,
        13,
        12,
        10,
        11,
        17,
        16,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19
      },
      {
        41,
        40,
        38,
        39,
        45,
        44,
        42,
        43,
        49,
        48,
        46,
        47,
        53,
        52,
        50,
        51,
        37,
        36,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        15,
        14,
        1,
        0,
        4,
        5,
        3,
        2,
        8,
        9,
        7,
        6,
        12,
        13,
        11,
        10,
        16,
        17,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18
      },
      {
        42,
        43,
        46,
        47,
        38,
        39,
        50,
        51,
        41,
        40,
        36,
        37,
        45,
        44,
        52,
        53,
        49,
        48,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        12,
        13,
        7,
        6,
        2,
        3,
        11,
        10,
        0,
        1,
        15,
        14,
        4,
        5,
        16,
        17,
        8,
        9,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32
      },
      {
        43,
        42,
        47,
        46,
        39,
        38,
        51,
        50,
        40,
        41,
        37,
        36,
        44,
        45,
        53,
        52,
        48,
        49,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        13,
        12,
        6,
        7,
        3,
        2,
        10,
        11,
        1,
        0,
        14,
        15,
        5,
        4,
        17,
        16,
        9,
        8,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33
      },
      {
        44,
        45,
        40,
        41,
        48,
        49,
        39,
        38,
        52,
        53,
        43,
        42,
        36,
        37,
        47,
        46,
        50,
        51,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        10,
        11,
        4,
        5,
        9,
        8,
        0,
        1,
        13,
        12,
        2,
        3,
        17,
        16,
        6,
        7,
        14,
        15,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20
      },
      {
        45,
        44,
        41,
        40,
        49,
        48,
        38,
        39,
        53,
        52,
        42,
        43,
        37,
        36,
        46,
        47,
        51,
        50,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        11,
        10,
        5,
        4,
        8,
        9,
        1,
        0,
        12,
        13,
        3,
        2,
        16,
        17,
        7,
        6,
        15,
        14,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21
      },
      {
        46,
        47,
        50,
        51,
        42,
        43,
        36,
        37,
        38,
        39,
        52,
        53,
        41,
        40,
        48,
        49,
        45,
        44,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        8,
        9,
        11,
        10,
        6,
        7,
        15,
        14,
        2,
        3,
        16,
        17,
        0,
        1,
        12,
        13,
        4,
        5,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31
      },
      {
        47,
        46,
        51,
        50,
        43,
        42,
        37,
        36,
        39,
        38,
        53,
        52,
        40,
        41,
        49,
        48,
        44,
        45,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        9,
        8,
        10,
        11,
        7,
        6,
        14,
        15,
        3,
        2,
        17,
        16,
        1,
        0,
        13,
        12,
        5,
        4,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30
      },
      {
        48,
        49,
        44,
        45,
        52,
        53,
        40,
        41,
        36,
        37,
        39,
        38,
        50,
        51,
        43,
        42,
        46,
        47,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        6,
        7,
        8,
        9,
        13,
        12,
        4,
        5,
        17,
        16,
        0,
        1,
        14,
        15,
        2,
        3,
        10,
        11,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23
      },
      {
        49,
        48,
        45,
        44,
        53,
        52,
        41,
        40,
        37,
        36,
        38,
        39,
        51,
        50,
        42,
        43,
        47,
        46,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        7,
        6,
        9,
        8,
        12,
        13,
        5,
        4,
        16,
        17,
        1,
        0,
        15,
        14,
        3,
        2,
        11,
        10,
        25,
        24,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22
      },
      {
        50,
        51,
        36,
        37,
        46,
        47,
        52,
        53,
        42,
        43,
        48,
        49,
        38,
        39,
        44,
        45,
        41,
        40,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        61,
        60,
        63,
        62,
        4,
        5,
        15,
        14,
        10,
        11,
        16,
        17,
        6,
        7,
        12,
        13,
        2,
        3,
        8,
        9,
        0,
        1,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28
      },
      {
        51,
        50,
        37,
        36,
        47,
        46,
        53,
        52,
        43,
        42,
        49,
        48,
        39,
        38,
        45,
        44,
        40,
        41,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
        61,
        62,
        63,
        5,
        4,
        14,
        15,
        11,
        10,
        17,
        16,
        7,
        6,
        13,
        12,
        3,
        2,
        9,
        8,
        1,
        0,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29
      },
      {
        52,
        53,
        48,
        49,
        36,
        37,
        44,
        45,
        50,
        51,
        40,
        41,
        46,
        47,
        39,
        38,
        42,
        43,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
        57,
        56,
        59,
        58,
        2,
        3,
        12,
        13,
        17,
        16,
        8,
        9,
        14,
        15,
        4,
        5,
        10,
        11,
        0,
        1,
        6,
        7,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24
      },
      {
        53,
        52,
        49,
        48,
        37,
        36,
        45,
        44,
        51,
        50,
        41,
        40,
        47,
        46,
        38,
        39,
        43,
        42,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
        56,
        57,
        58,
        59,
        3,
        2,
        13,
        12,
        16,
        17,
        9,
        8,
        15,
        14,
        5,
        4,
        11,
        10,
        1,
        0,
        7,
        6,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25
      },
      {
        54,
        55,
        57,
        56,
        71,
        70,
        58,
        59,
        68,
        69,
        61,
        60,
        67,
        66,
        62,
        63,
        64,
        65,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        28,
        29,
        20,
        21,
        18,
        19,
        23,
        22,
        35,
        34,
        24,
        25,
        32,
        33,
        27,
        26,
        31,
        30,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5
      },
      {
        55,
        54,
        56,
        57,
        70,
        71,
        59,
        58,
        69,
        68,
        60,
        61,
        66,
        67,
        63,
        62,
        65,
        64,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        29,
        28,
        21,
        20,
        19,
        18,
        22,
        23,
        34,
        35,
        25,
        24,
        33,
        32,
        26,
        27,
        30,
        31,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4
      },
      {
        56,
        57,
        59,
        58,
        55,
        54,
        60,
        61,
        70,
        71,
        63,
        62,
        69,
        68,
        64,
        65,
        66,
        67,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        30,
        31,
        22,
        23,
        20,
        21,
        25,
        24,
        19,
        18,
        26,
        27,
        34,
        35,
        29,
        28,
        33,
        32,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8
      },
      {
        57,
        56,
        58,
        59,
        54,
        55,
        61,
        60,
        71,
        70,
        62,
        63,
        68,
        69,
        65,
        64,
        67,
        66,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        31,
        30,
        23,
        22,
        21,
        20,
        24,
        25,
        18,
        19,
        27,
        26,
        35,
        34,
        28,
        29,
        32,
        33,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9
      },
      {
        58,
        59,
        61,
        60,
        57,
        56,
        62,
        63,
        54,
        55,
        65,
        64,
        71,
        70,
        66,
        67,
        68,
        69,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        32,
        33,
        24,
        25,
        22,
        23,
        27,
        26,
        21,
        20,
        28,
        29,
        18,
        19,
        31,
        30,
        35,
        34,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13
      },
      {
        59,
        58,
        60,
        61,
        56,
        57,
        63,
        62,
        55,
        54,
        64,
        65,
        70,
        71,
        67,
        66,
        69,
        68,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        33,
        32,
        25,
        24,
        23,
        22,
        26,
        27,
        20,
        21,
        29,
        28,
        19,
        18,
        30,
        31,
        34,
        35,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12
      },
      {
        60,
        61,
        63,
        62,
        59,
        58,
        64,
        65,
        56,
        57,
        67,
        66,
        55,
        54,
        68,
        69,
        70,
        71,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        34,
        35,
        26,
        27,
        24,
        25,
        29,
        28,
        23,
        22,
        30,
        31,
        20,
        21,
        33,
        32,
        19,
        18,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16
      },
      {
        61,
        60,
        62,
        63,
        58,
        59,
        65,
        64,
        57,
        56,
        66,
        67,
        54,
        55,
        69,
        68,
        71,
        70,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        35,
        34,
        27,
        26,
        25,
        24,
        28,
        29,
        22,
        23,
        31,
        30,
        21,
        20,
        32,
        33,
        18,
        19,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17
      },
      {
        62,
        63,
        65,
        64,
        61,
        60,
        66,
        67,
        58,
        59,
        69,
        68,
        57,
        56,
        70,
        71,
        54,
        55,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        18,
        19,
        28,
        29,
        26,
        27,
        31,
        30,
        25,
        24,
        32,
        33,
        22,
        23,
        35,
        34,
        21,
        20,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14
      },
      {
        63,
        62,
        64,
        65,
        60,
        61,
        67,
        66,
        59,
        58,
        68,
        69,
        56,
        57,
        71,
        70,
        55,
        54,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        19,
        18,
        29,
        28,
        27,
        26,
        30,
        31,
        24,
        25,
        33,
        32,
        23,
        22,
        34,
        35,
        20,
        21,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15
      },
      {
        64,
        65,
        67,
        66,
        63,
        62,
        68,
        69,
        60,
        61,
        71,
        70,
        59,
        58,
        54,
        55,
        56,
        57,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        47,
        46,
        20,
        21,
        30,
        31,
        28,
        29,
        33,
        32,
        27,
        26,
        34,
        35,
        24,
        25,
        19,
        18,
        23,
        22,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6,
        10,
        11
      },
      {
        65,
        64,
        66,
        67,
        62,
        63,
        69,
        68,
        61,
        60,
        70,
        71,
        58,
        59,
        55,
        54,
        57,
        56,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        46,
        47,
        21,
        20,
        31,
        30,
        29,
        28,
        32,
        33,
        26,
        27,
        35,
        34,
        25,
        24,
        18,
        19,
        22,
        23,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7,
        11,
        10
      },
      {
        66,
        67,
        69,
        68,
        65,
        64,
        70,
        71,
        62,
        63,
        55,
        54,
        61,
        60,
        56,
        57,
        58,
        59,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        42,
        43,
        22,
        23,
        32,
        33,
        30,
        31,
        35,
        34,
        29,
        28,
        18,
        19,
        26,
        27,
        21,
        20,
        25,
        24,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3,
        7,
        6
      },
      {
        67,
        66,
        68,
        69,
        64,
        65,
        71,
        70,
        63,
        62,
        54,
        55,
        60,
        61,
        57,
        56,
        59,
        58,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        43,
        42,
        23,
        22,
        33,
        32,
        31,
        30,
        34,
        35,
        28,
        29,
        19,
        18,
        27,
        26,
        20,
        21,
        24,
        25,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2,
        6,
        7
      },
      {
        68,
        69,
        71,
        70,
        67,
        66,
        54,
        55,
        64,
        65,
        57,
        56,
        63,
        62,
        58,
        59,
        60,
        61,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        39,
        38,
        24,
        25,
        34,
        35,
        32,
        33,
        19,
        18,
        31,
        30,
        20,
        21,
        28,
        29,
        23,
        22,
        27,
        26,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0,
        2,
        3
      },
      {
        69,
        68,
        70,
        71,
        66,
        67,
        55,
        54,
        65,
        64,
        56,
        57,
        62,
        63,
        59,
        58,
        61,
        60,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        38,
        39,
        25,
        24,
        35,
        34,
        33,
        32,
        18,
        19,
        30,
        31,
        21,
        20,
        29,
        28,
        22,
        23,
        26,
        27,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1,
        3,
        2
      },
      {
        70,
        71,
        55,
        54,
        69,
        68,
        56,
        57,
        66,
        67,
        59,
        58,
        65,
        64,
        60,
        61,
        62,
        63,
        39,
        38,
        42,
        43,
        47,
        46,
        50,
        51,
        37,
        36,
        52,
        53,
        49,
        48,
        44,
        45,
        41,
        40,
        26,
        27,
        18,
        19,
        34,
        35,
        21,
        20,
        33,
        32,
        22,
        23,
        30,
        31,
        25,
        24,
        29,
        28,
        2,
        3,
        7,
        6,
        10,
        11,
        15,
        14,
        17,
        16,
        12,
        13,
        9,
        8,
        4,
        5,
        1,
        0
      },
      {
        71,
        70,
        54,
        55,
        68,
        69,
        57,
        56,
        67,
        66,
        58,
        59,
        64,
        65,
        61,
        60,
        63,
        62,
        38,
        39,
        43,
        42,
        46,
        47,
        51,
        50,
        36,
        37,
        53,
        52,
        48,
        49,
        45,
        44,
        40,
        41,
        27,
        26,
        19,
        18,
        35,
        34,
        20,
        21,
        32,
        33,
        23,
        22,
        31,
        30,
        24,
        25,
        28,
        29,
        3,
        2,
        6,
        7,
        11,
        10,
        14,
        15,
        16,
        17,
        13,
        12,
        8,
        9,
        5,
        4,
        0,
        1
      }
    }
  |>,
  "fusion" -> <|
    "identity" -> "A1g",
    "irreps" -> {
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "E3g",
      "E4g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "1E9hg",
      "2E9hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "1E9hu",
      "2E9hu"
    },
    "kind" -> "table",
    "n_irreps" -> 24,
    "products" -> {
      <|
        "a" -> "A1g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_3/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E5hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_3/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E5hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E1hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E1hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E3hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E3hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_7/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E7hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_5/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_3/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_7/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E7hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_5/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_3/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_3/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E5hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_7/2,u",
        "terms" -> {<|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_3/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E5hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_7/2,g",
        "terms" -> {<|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E1hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E1hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E2u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E3hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E3hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E1hg",
        "diagonal" -> False,
        "display" -> "E_7/2,u + 1E_9/2,u + 2E_9/2,u",
        "terms" -> {
          <|"irrep" -> "E7hu", "mult" -> 1|>,
          <|"irrep" -> "1E9hu", "mult" -> 1|>,
          <|"irrep" -> "2E9hu", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_5/2,u + E_7/2,u",
        "terms" -> {<|"irrep" -> "E5hu", "mult" -> 1|>, <|"irrep" -> "E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_3/2,u + E_5/2,u",
        "terms" -> {<|"irrep" -> "E3hu", "mult" -> 1|>, <|"irrep" -> "E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u + E_3/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>, <|"irrep" -> "E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_1/2,u",
        "terms" -> {<|"irrep" -> "E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_7/2,g + 1E_9/2,g + 2E_9/2,g",
        "terms" -> {
          <|"irrep" -> "E7hg", "mult" -> 1|>,
          <|"irrep" -> "1E9hg", "mult" -> 1|>,
          <|"irrep" -> "2E9hg", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_5/2,g + E_7/2,g",
        "terms" -> {<|"irrep" -> "E5hg", "mult" -> 1|>, <|"irrep" -> "E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_3/2,g + E_5/2,g",
        "terms" -> {<|"irrep" -> "E3hg", "mult" -> 1|>, <|"irrep" -> "E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g + E_3/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>, <|"irrep" -> "E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_1/2,g",
        "terms" -> {<|"irrep" -> "E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E1hg",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_1g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E1g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E1g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E3hg",
        "diagonal" -> False,
        "display" -> "E_1g + E_2g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_2g + E_3g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_3g + E_4g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_4g",
        "terms" -> {<|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_4g",
        "terms" -> {<|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_1u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E1u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_2u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_2u + E_3u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>, <|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_3u + E_4u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_4u",
        "terms" -> {<|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_4u",
        "terms" -> {<|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E3hg",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_3g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E3g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E5hg",
        "diagonal" -> False,
        "display" -> "E_1g + E_4g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_2g + E_4g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_3g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_3g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_2u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_3u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E3u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_4u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_2u + E_4u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_3u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_3u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E5hg",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_4g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E4g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E7hg",
        "diagonal" -> False,
        "display" -> "E_1g + E_3g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_2u + E_3u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>, <|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_4u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_4u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E4u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_3u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E7hg",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_3u + E_4u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_2u + E_4u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>, <|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1u + E_3u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>, <|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "A_1u + A_2u + E_2u",
        "terms" -> {
          <|"irrep" -> "A1u", "mult" -> 1|>,
          <|"irrep" -> "A2u", "mult" -> 1|>,
          <|"irrep" -> "E2u", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "antisymmetric" -> {},
        "b" -> "1E9hg",
        "diagonal" -> True,
        "display" -> "A_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "A_1g",
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_4u",
        "terms" -> {<|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "antisymmetric" -> {},
        "b" -> "2E9hg",
        "diagonal" -> True,
        "display" -> "A_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "E1hu",
        "diagonal" -> False,
        "display" -> "E_4u",
        "terms" -> {<|"irrep" -> "E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_3u",
        "terms" -> {<|"irrep" -> "E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_2u",
        "terms" -> {<|"irrep" -> "E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1u",
        "terms" -> {<|"irrep" -> "E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "A_1u",
        "terms" -> {<|"irrep" -> "A1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "A_2u",
        "terms" -> {<|"irrep" -> "A2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hu",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E1hu",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_1g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E1g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E1g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1hu",
        "b" -> "E3hu",
        "diagonal" -> False,
        "display" -> "E_1g + E_2g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hu",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_2g + E_3g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hu",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_3g + E_4g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_4g",
        "terms" -> {<|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_4g",
        "terms" -> {<|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hu",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E3hu",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_3g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E3g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3hu",
        "b" -> "E5hu",
        "diagonal" -> False,
        "display" -> "E_1g + E_4g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hu",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_2g + E_4g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_3g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_3g",
        "terms" -> {<|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hu",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E5hu",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_4g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E4g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E4g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5hu",
        "b" -> "E7hu",
        "diagonal" -> False,
        "display" -> "E_1g + E_3g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>, <|"irrep" -> "E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_2g",
        "terms" -> {<|"irrep" -> "E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hu",
        "antisymmetric" -> {<|"irrep" -> "A1g", "mult" -> 1|>},
        "b" -> "E7hu",
        "diagonal" -> True,
        "display" -> "{A_1g} + A_2g + E_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>, <|"irrep" -> "E2g", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1g", "mult" -> 1|>,
          <|"irrep" -> "A2g", "mult" -> 1|>,
          <|"irrep" -> "E2g", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "E_1g",
        "terms" -> {<|"irrep" -> "E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hu",
        "antisymmetric" -> {},
        "b" -> "1E9hu",
        "diagonal" -> True,
        "display" -> "A_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "A_1g",
        "terms" -> {<|"irrep" -> "A1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hu",
        "antisymmetric" -> {},
        "b" -> "2E9hu",
        "diagonal" -> True,
        "display" -> "A_2g",
        "symmetric" -> {<|"irrep" -> "A2g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "A2g", "mult" -> 1|>}
      |>
    },
    "vector_products" -> "rotation/D9d#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_2 x (Z_9 : Z_4)",
    "alternative_names" -> {},
    "altmann_T" -> 48,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {"C9", "bC92", "bC94"},
        {"bC9", "C92", "C94"},
        {"C3"},
        {"bC3"},
        {"C2", "bC2", "sd", "bsd"},
        {"i", "bi"},
        {"S18", "bS18", "S185", "bS185", "S187", "bS187"},
        {"S6", "bS6"}
      },
      "induced_class_orbits" -> {
        {"E"},
        {"bE"},
        {"C9"},
        {"bC9"},
        {"C92"},
        {"bC92"},
        {"C3"},
        {"bC3"},
        {"C94"},
        {"bC94"},
        {"C2", "bC2"},
        {"i"},
        {"bi"},
        {"S18"},
        {"bS18"},
        {"S6"},
        {"bS6"},
        {"S185"},
        {"bS185"},
        {"S187"},
        {"bS187"},
        {"sd", "bsd"}
      },
      "induced_irrep_orbits" -> {
        {"A1g"},
        {"A2g"},
        {"E1g"},
        {"E2g"},
        {"E3g"},
        {"E4g"},
        {"A1u"},
        {"A2u"},
        {"E1u"},
        {"E2u"},
        {"E3u"},
        {"E4u"},
        {"E1hg"},
        {"E3hg"},
        {"E5hg"},
        {"E7hg"},
        {"1E9hg", "2E9hg"},
        {"E1hu"},
        {"E3hu"},
        {"E5hu"},
        {"E7hu"},
        {"1E9hu", "2E9hu"}
      },
      "induced_order" -> 36,
      "inner_order" -> 18,
      "irrep_orbits" -> {
        {"A1g"},
        {"A2g"},
        {"E1g", "E2g", "E4g"},
        {"E3g"},
        {"A1u", "A2u"},
        {"E1u", "E2u", "E4u"},
        {"E3u"},
        {"E1hg", "E5hg", "E7hg", "E1hu", "E5hu", "E7hu"},
        {"E3hg", "E3hu"},
        {"1E9hg", "2E9hg", "1E9hu", "2E9hu"}
      },
      "order" -> 432,
      "outer_order" -> 24
    |>,
    "center" -> <|
      "double_class" -> "2S2",
      "index" -> 18,
      "node" -> "n06",
      "order" -> 4,
      "symbol" -> "2C_i"
    |>,
    "centralizer" -> <|"normalizer_index" -> 36, "symbol" -> "2C_i"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "C9",
      "index" -> 8,
      "node" -> "n12",
      "order" -> 9,
      "symbol" -> "C_9"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/D9d#",
    "gap_smallgroup_id" -> {72, 7},
    "hermann_mauguin" -> "^d-9m",
    "hk" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "normalizer" -> <|"index" -> 2, "symbol" -> "2D_18h"|>,
    "order" -> 72,
    "product_form" -> <|
      "count" -> <|"direct" -> 4, "semidirect" -> 5|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E", "bC2", "bC3", "bC9", "bC92", "bC94", "bE"},
            "class_size" -> 1,
            "double_class" -> "2D9",
            "node" -> "n20",
            "order" -> 36,
            "symbol" -> "2D_9"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "double_class" -> "S2",
            "node" -> "n02",
            "order" -> 2,
            "symbol" -> "C_i"
          |>,
          "symbol" -> "2D_9 x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E", "bC2", "bC3", "bC9", "bC92", "bC94", "bE"},
            "class_size" -> 1,
            "double_class" -> "2D9",
            "node" -> "n20",
            "order" -> 36,
            "symbol" -> "2D_9"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bi"},
            "class_size" -> 1,
            "double_class" -> "S2b",
            "node" -> "n03",
            "order" -> 2,
            "symbol" -> "C_ib"
          |>,
          "symbol" -> "2D_9 x C_ib"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE", "bsd", "sd"},
            "class_size" -> 1,
            "double_class" -> "2C9v",
            "node" -> "n22",
            "order" -> 36,
            "symbol" -> "2C_9v"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "double_class" -> "S2",
            "node" -> "n02",
            "order" -> 2,
            "symbol" -> "C_i"
          |>,
          "symbol" -> "2C_9v x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE", "bsd", "sd"},
            "class_size" -> 1,
            "double_class" -> "2C9v",
            "node" -> "n22",
            "order" -> 36,
            "symbol" -> "2C_9v"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bi"},
            "class_size" -> 1,
            "double_class" -> "S2b",
            "node" -> "n03",
            "order" -> 2,
            "symbol" -> "C_ib"
          |>,
          "symbol" -> "2C_9v x C_ib"
        |>
      },
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "S18", "S185", "bC3", "bC9", "bS187", "bS6", "i"},
            "class_size" -> 1,
            "double_class" -> "S18",
            "node" -> "n17",
            "order" -> 18,
            "symbol" -> "S_18"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "class_size" -> 9,
            "double_class" -> "2C2",
            "node" -> "n05",
            "order" -> 4,
            "symbol" -> "2C_2"
          |>,
          "symbol" -> "S_18 : 2C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "S18", "S185", "bC3", "bC9", "bS187", "bS6", "i"},
            "class_size" -> 1,
            "double_class" -> "S18",
            "node" -> "n17",
            "order" -> 18,
            "symbol" -> "S_18"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bE", "bsd", "sd"},
            "class_size" -> 9,
            "double_class" -> "2C1v",
            "node" -> "n07",
            "order" -> 4,
            "symbol" -> "2C_s"
          |>,
          "symbol" -> "S_18 : 2C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "S187", "S6", "bC3", "bC9", "bS18", "bS185", "bi"},
            "class_size" -> 1,
            "double_class" -> "S18b",
            "node" -> "n18",
            "order" -> 18,
            "symbol" -> "S_18b"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "class_size" -> 9,
            "double_class" -> "2C2",
            "node" -> "n05",
            "order" -> 4,
            "symbol" -> "2C_2"
          |>,
          "symbol" -> "S_18b : 2C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "S187", "S6", "bC3", "bC9", "bS18", "bS185", "bi"},
            "class_size" -> 1,
            "double_class" -> "S18b",
            "node" -> "n18",
            "order" -> 18,
            "symbol" -> "S_18b"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bE", "bsd", "sd"},
            "class_size" -> 9,
            "double_class" -> "2C1v",
            "node" -> "n07",
            "order" -> 4,
            "symbol" -> "2C_s"
          |>,
          "symbol" -> "S_18b : 2C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "bC3", "bC9"},
            "class_size" -> 1,
            "double_class" -> "C9",
            "node" -> "n12",
            "order" -> 9,
            "symbol" -> "C_9"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE", "bi", "bsd", "i", "sd"},
            "class_size" -> 9,
            "double_class" -> "2C2h",
            "node" -> "n11",
            "order" -> 8,
            "symbol" -> "2C_2h"
          |>,
          "symbol" -> "C_9 : 2C_2h"
        |>
      },
      "su2_subgroup" -> <|
        "double_class" -> "2D9",
        "improper_complements" -> {
          <|"double_class" -> "S2", "kind" -> "direct", "node" -> "n02", "symbol" -> "C_i"|>,
          <|"double_class" -> "S2b", "kind" -> "direct", "node" -> "n03", "symbol" -> "C_ib"|>
        },
        "index" -> 2,
        "node" -> "n20",
        "symbol" -> "2D_9"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {2}, "order" -> 2|>,
    "su2_subgroup" -> "2D_9",
    "symbol" -> "2D_9d",
    "symmetry_number" -> "rotation/D9d#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/D9d#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 4, "poly" -> <|"2" -> 1|>|>,
        <|"degree" -> 18, "poly" -> <|"0" -> 1, "18" -> -1|>|>,
        <|"degree" -> 20, "poly" -> <|"1" -> 1, "19" -> 1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {4, 18},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 36,
      "relation" -> <|
        "degree" -> 40,
        "terms" -> {
          <|"exponents" -> {0, 0, 2}, "value" -> -1|>,
          <|"exponents" -> {1, 2, 0}, "value" -> 1|>,
          <|"exponents" -> {10, 0, 0}, "value" -> 4|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 18, "poly" -> <|"0" -> 1, "18" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "A_2g",
          "irrep_id" -> "A2g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"0" -> 1, "9" -> 1|>|>,
            <|"degree" -> 11, "poly" -> <|"1" -> 1, "10" -> -1|>|>
          },
          "hilbert_series" -> <|"denominator" -> {4, 18}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"0" -> 1, "9" -> -1|>|>,
            <|"degree" -> 11, "poly" -> <|"1" -> 1, "10" -> 1|>|>
          },
          "hilbert_series" -> <|"denominator" -> {4, 18}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>
      },
      "type" -> "D_11"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2,u",
          "irrep_id" -> "E1hu"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 6}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_3/2,u",
          "irrep_id" -> "E3hu"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2,u",
          "irrep_id" -> "E5hu"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 18},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2,u",
          "irrep_id" -> "E7hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "1E_9/2,u",
          "irrep_id" -> "1E9hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "2E_9/2,u",
          "irrep_id" -> "2E9hu"
        |>
      },
      "levels" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "kind" -> "complex pair",
          "members" -> {"1E9hg", "2E9hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "kind" -> "complex pair",
          "members" -> {"1E9hu", "2E9hu"}
        |>
      }
    |>,
    "vector_pairs" -> "rotation/D9d#/invariants/vector_pairs"
  |>,
  "jj_configurations" -> <|
    "levels" -> {
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E1hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E3hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E3hg", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E5hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E5hg", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E7hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E7hg", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E9hg", "2E9hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E9hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E1hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E3hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E3hu", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E5hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E5hu", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E7hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E7hu", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E9hu", "2E9hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E9hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>
        }
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2D9d.json.gz",
    "levels" -> {
      <|
        "dimension" -> 2,
        "level" -> "E1hg",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E1g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 3,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 2, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3hg",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E3g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 2,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E5hg",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E4g", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E7hg",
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E9hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E9hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E1hu",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E1g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 3,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 2, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3hu",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E3g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 2,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E5hu",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E4g", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E7hu",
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
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E9hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E9hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "A1g", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 0, "operator_span" -> 0, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 0, 0, 0, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 1|>,
            <|"irrep" -> "A2g", "multiplicity" -> 1|>,
            <|"irrep" -> "E1g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 3,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 2, 0, 2, 0}|>,
          "polar" -> <|"count" -> {1, 0, 2, 0, 2}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 4,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1g", "multiplicity" -> 2|>,
            <|"irrep" -> "A2g", "multiplicity" -> 2|>,
            <|"irrep" -> "E1g", "multiplicity" -> 3|>,
            <|"irrep" -> "E2g", "multiplicity" -> 2|>,
            <|"irrep" -> "E3g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 8,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 5, 0, 8, 0}|>,
          "polar" -> <|"count" -> {2, 0, 7, 0, 8}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {0, 5, 0, 3, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 1, 0, 5, 0, 2}
          |>,
          "polar" -> <|
            "denominator" -> {2, 18},
            "numerator" -> {2, 0, 5, 0, 1, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 3, 0, 5}
          |>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/D9d#/orbifold",
  "schema" -> "point-group-atlas/double/group/1",
  "spin_orbit_levels" -> <|
    "levels" -> {
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {<|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_1g",
        "orbital_id" -> "A1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {<|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_2g",
        "orbital_id" -> "A2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_1g",
        "orbital_id" -> "E1g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_2g",
        "orbital_id" -> "E2g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "A_1g", "irrep_id" -> "A1g", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2g", "irrep_id" -> "A2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3g",
        "orbital_id" -> "E3g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_1g", "irrep_id" -> "E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2g", "irrep_id" -> "E2g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3g", "irrep_id" -> "E3g", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4g", "irrep_id" -> "E4g", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4g",
        "orbital_id" -> "E4g",
        "terms" -> {
          <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {<|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_1u",
        "orbital_id" -> "A1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {<|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_2u",
        "orbital_id" -> "A2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_1u",
        "orbital_id" -> "E1u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_2u",
        "orbital_id" -> "E2u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "A_1u", "irrep_id" -> "A1u", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2u", "irrep_id" -> "A2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3u",
        "orbital_id" -> "E3u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_1u", "irrep_id" -> "E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2u", "irrep_id" -> "E2u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3u", "irrep_id" -> "E3u", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4u", "irrep_id" -> "E4u", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4u",
        "orbital_id" -> "E4u",
        "terms" -> {
          <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "multiplicity" -> 2|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>
    },
    "twoS_range" -> {1, 7}
  |>,
  "spin_orbitals" -> <|
    "form" -> "LS",
    "shells" -> {
      <|
        "functions" -> {"s"},
        "l" -> 0,
        "levels" -> {
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,g",
                "irrep_id" -> "E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> -1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_1g",
            "orbital_id" -> "A1g"
          |>
        },
        "shell" -> "s"
      |>,
      <|
        "functions" -> {"p_x", "p_y", "p_z"},
        "l" -> 1,
        "levels" -> {
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,u",
                "irrep_id" -> "E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "p_z", "twoMs" -> -1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"c" -> -1 Exp[2 Pi I/4], "function" -> "p_z", "twoMs" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_2u",
            "orbital_id" -> "A2u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,u",
                "irrep_id" -> "E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2,u",
                "irrep_id" -> "E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1u",
            "orbital_id" -> "E1u"
          |>
        },
        "shell" -> "p"
      |>,
      <|
        "functions" -> {"d_z2", "d_x2-y2", "d_xy", "d_yz", "d_zx"},
        "l" -> 2,
        "levels" -> {
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,g",
                "irrep_id" -> "E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> -1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_1g",
            "orbital_id" -> "A1g"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,g",
                "irrep_id" -> "E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2,g",
                "irrep_id" -> "E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1g",
            "orbital_id" -> "E1g"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2,g",
                "irrep_id" -> "E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> 1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "d_x2-y2", "twoMs" -> -1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_5/2,g",
                "irrep_id" -> "E5hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> -1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_2g",
            "orbital_id" -> "E2g"
          |>
        },
        "shell" -> "d"
      |>,
      <|
        "functions" -> {"f_z3", "f_xz2", "f_yz2", "f_z(x2-y2)", "f_xyz", "f_x(x2-3y2)", "f_y(3x2-y2)"},
        "l" -> 3,
        "levels" -> {
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,u",
                "irrep_id" -> "E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "f_z3", "twoMs" -> -1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_z3", "twoMs" -> 1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_2u",
            "orbital_id" -> "A2u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2,u",
                "irrep_id" -> "E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2,u",
                "irrep_id" -> "E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1u",
            "orbital_id" -> "E1u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2,u",
                "irrep_id" -> "E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> 2, "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> -2, "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_5/2,u",
                "irrep_id" -> "E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> 2, "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> 2, "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_2u",
            "orbital_id" -> "E2u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_5/2,u",
                "irrep_id" -> "E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_7/2,u",
                "irrep_id" -> "E7hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> 1, "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_3u",
            "orbital_id" -> "E3u"
          |>
        },
        "shell" -> "f"
      |>
    }
  |>,
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 9,
      "residues" -> {
        <|"irrep" -> "E_1/2,g", "irrep_id" -> "E1hg", "residues" -> {1, 8}|>,
        <|"irrep" -> "E_3/2,g", "irrep_id" -> "E3hg", "residues" -> {3, 6}|>,
        <|"irrep" -> "E_5/2,g", "irrep_id" -> "E5hg", "residues" -> {4, 5}|>,
        <|"irrep" -> "E_7/2,g", "irrep_id" -> "E7hg", "residues" -> {2, 7}|>,
        <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "residues" -> {0}|>,
        <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "residues" -> {0}|>,
        <|"irrep" -> "E_1/2,u", "irrep_id" -> "E1hu", "residues" -> {}|>,
        <|"irrep" -> "E_3/2,u", "irrep_id" -> "E3hu", "residues" -> {}|>,
        <|"irrep" -> "E_5/2,u", "irrep_id" -> "E5hu", "residues" -> {}|>,
        <|"irrep" -> "E_7/2,u", "irrep_id" -> "E7hu", "residues" -> {}|>,
        <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "residues" -> {}|>,
        <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "residues" -> {}|>
      }
    |>,
    "closed_form" -> <|
      "abelian_index" -> 2,
      "abelian_part" -> "2S_2N",
      "cases" -> {
        <|
          "case" -> "2G abelian (there is no flip)",
          "dim" -> 1,
          "kind" -> "single_ket",
          "vectors" -> "|j,m>; for the second irrep of a complex pair (-1)^(j+m) |j,m>, the image under time reversal of the first irrep's |j,-m>; for a real irrep the copies |j,m>, -(-1)^(j-m) |j,-m> (m > 0), a pair"
        |>,
        <|
          "case" -> "chi_m != chi_-m",
          "dim" -> 2,
          "kind" -> "partner_pair",
          "vectors" -> "mu = 1: |j,m_1>; mu = 2: c |j,-m_1>, c = +1 or -1 (the partner law), both times i when c = (-1)^(j-m_1)"
        |>,
        <|
          "case" -> "chi_m = chi_-m, m > 0",
          "dim" -> 1,
          "kind" -> "pm_pair",
          "vectors" -> "|j,m> + s |j,-m>: s = +1 and s = -1 for the flip (C_2x, 0), s = +i and s = -i for the flip (sigma_v(xz), 0); for the second irrep of a complex pair times conj(s) (-1)^(j-m)"
        |>
      },
      "flip" -> "C_2x",
      "multiplicity" -> {
        <|
          "formula" -> "floor(2J/18) + floor((2J+1)/18) + 1",
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg"
        |>,
        <|
          "formula" -> "floor((2J+3)/6) - floor((2J+9)/18)",
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg"
        |>,
        <|"formula" -> "floor((2J+5)/9)", "irrep" -> "E_5/2,g", "irrep_id" -> "E5hg"|>,
        <|
          "formula" -> "floor((2J+7)/18) + floor((2J+11)/18)",
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg"
        |>,
        <|"formula" -> "floor((2J+9)/18)", "irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg"|>,
        <|"formula" -> "floor((2J+9)/18)", "irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg"|>,
        <|"formula" -> "0", "irrep" -> "E_1/2,u", "irrep_id" -> "E1hu"|>,
        <|"formula" -> "0", "irrep" -> "E_3/2,u", "irrep_id" -> "E3hu"|>,
        <|"formula" -> "0", "irrep" -> "E_5/2,u", "irrep_id" -> "E5hu"|>,
        <|"formula" -> "0", "irrep" -> "E_7/2,u", "irrep_id" -> "E7hu"|>,
        <|"formula" -> "0", "irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu"|>
      },
      "parity_label_map" -> <|
        "1E_9/2,g" -> "1E_9/2,u",
        "1E_9/2,u" -> "1E_9/2,g",
        "2E_9/2,g" -> "2E_9/2,u",
        "2E_9/2,u" -> "2E_9/2,g",
        "E_1/2,g" -> "E_1/2,u",
        "E_1/2,u" -> "E_1/2,g",
        "E_3/2,g" -> "E_3/2,u",
        "E_3/2,u" -> "E_3/2,g",
        "E_5/2,g" -> "E_5/2,u",
        "E_5/2,u" -> "E_5/2,g",
        "E_7/2,g" -> "E_7/2,u",
        "E_7/2,u" -> "E_7/2,g"
      |>,
      "parity_rule" -> "D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity",
      "structure_theorem" -> "A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>"
    |>,
    "enumerated" -> <|
      "block_count" -> 73,
      "blocks" -> {
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 1,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 3,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 5,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 7,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 9,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 9,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 9,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 9,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 9,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 9,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 11,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 13,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 15,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 17,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 19|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 19,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> -1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 1,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 19|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 3,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg",
          "kappa" -> 3,
          "kind" -> "partner_pair",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -21|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> 21|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 5,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> -13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 7,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> Exp[2 Pi I/4], "twoM" -> 11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1 Exp[2 Pi I/4], "twoM" -> -11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> 1,
          "seed_twoM" -> 9,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> 1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "pm_pair",
          "seed_sign" -> -1,
          "seed_twoM" -> 9,
          "twoJ" -> 21,
          "vectors" -> {
            <|
              "components" -> {<|"e" -> -1, "twoM" -> 9|>, <|"e" -> 1, "twoM" -> -9|>},
              "mu" -> 1
            |>
          }
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 18},
      "numerators" -> {
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1/2,g",
          "irrep_id" -> "E1hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2,g",
          "irrep_id" -> "E3hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2,g",
          "irrep_id" -> "E5hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1},
          "irrep" -> "E_7/2,g",
          "irrep_id" -> "E7hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>,
        <|"coefficients" -> {}, "irrep" -> "E_1/2,u", "irrep_id" -> "E1hu"|>,
        <|"coefficients" -> {}, "irrep" -> "E_3/2,u", "irrep_id" -> "E3hu"|>,
        <|"coefficients" -> {}, "irrep" -> "E_5/2,u", "irrep_id" -> "E5hu"|>,
        <|"coefficients" -> {}, "irrep" -> "E_7/2,u", "irrep_id" -> "E7hu"|>,
        <|"coefficients" -> {}, "irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu"|>
      }
    |>,
    "integer_J" -> "rotation/D9d#/subduction_basis",
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 9,
    "count" -> 24,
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
        "normalizer_order" -> 72,
        "preimage_node" -> "n01",
        "subgroup" -> <|"double_class" -> "C1", "index" -> 72, "order" -> 1, "symbol" -> "C_1"|>,
        "transversal" -> {
          0,
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8,
          9,
          10,
          11,
          12,
          13,
          14,
          15,
          16,
          17,
          18,
          19,
          20,
          21,
          22,
          23,
          24,
          25,
          26,
          27,
          28,
          29,
          30,
          31,
          32,
          33,
          34,
          35,
          36,
          37,
          38,
          39,
          40,
          41,
          42,
          43,
          44,
          45,
          46,
          47,
          48,
          49,
          50,
          51,
          52,
          53,
          54,
          55,
          56,
          57,
          58,
          59,
          60,
          61,
          62,
          63,
          64,
          65,
          66,
          67,
          68,
          69,
          70,
          71
        }
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1},
        "id" -> "n01",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 36, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/0/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 36},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 36},
          "setting" -> {
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 1,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n06",
        "subgroup" -> <|"double_class" -> "S2", "index" -> 36, "order" -> 2, "symbol" -> "S_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 37},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 37},
          "setting" -> {
            <|
              "g_class" -> "bi",
              "g_index" -> 37,
              "g_symbol" -> "bar i",
              "h_index" -> 1,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n06",
        "subgroup" -> <|"double_class" -> "S2b", "index" -> 36, "order" -> 2, "symbol" -> "S_2b"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 11, 13},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 11, 13},
          "setting" -> {
            <|
              "g_class" -> "bC3",
              "g_index" -> 11,
              "g_symbol" -> "bar C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n08",
        "subgroup" -> <|"double_class" -> "C3", "index" -> 24, "order" -> 3, "symbol" -> "C_3"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23, 36, 37, 38, 39, 40, 41, 54, 55, 56, 57, 58, 59}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 19, 18},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/1/subduction"
          |>
        },
        "class_size" -> 9,
        "elements" -> {0, 1, 18, 19},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 18, 19},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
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
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 18, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 36, 38, 40, 42, 44, 46, 48, 50, 52},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 36, 37},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 36, 37},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 2,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A1hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2S2", "index" -> 18, "order" -> 4, "symbol" -> "2S_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 55, 54},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "bsd",
                "g_index" -> 55,
                "g_symbol" -> "bar sigma_d",
                "h_index" -> 2,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 2/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 2/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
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
                    "irrep" -> "2E1h",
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
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 5/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 5/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 2/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 2/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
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
                    "irrep" -> "2E1h",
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
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 5/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|
                        "mu" -> 1,
                        "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 5/9], "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {
                  <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/3/subduction"
          |>
        },
        "class_size" -> 9,
        "elements" -> {0, 1, 54, 55},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 54, 55},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 54,
              "g_symbol" -> "sigma_d",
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
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 2/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 2/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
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
                "irrep" -> "2E1h",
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
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 5/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 5/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 2/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 2/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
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
                "irrep" -> "2E1h",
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
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 5/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 5/9], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 18, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/3/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11, 12, 13},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C3",
              "g_index" -> 10,
              "g_symbol" -> "C_3",
              "h_index" -> 2,
              "h_symbol" -> "C_3"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A3h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C3", "index" -> 12, "order" -> 6, "symbol" -> "2C_3"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22, 36, 38, 40, 54, 56, 58},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/4/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 11, 13, 36, 43, 45},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 11, 13, 36, 43, 45},
          "setting" -> {
            <|
              "g_class" -> "bC3",
              "g_index" -> 11,
              "g_symbol" -> "bar C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 3,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n14",
        "subgroup" -> <|"double_class" -> "S6", "index" -> 12, "order" -> 6, "symbol" -> "S_6"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 11, 13, 37, 42, 44},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 11, 13, 37, 42, 44},
          "setting" -> {
            <|
              "g_class" -> "bC3",
              "g_index" -> 11,
              "g_symbol" -> "bar C_3",
              "h_index" -> 1,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "bi",
              "g_index" -> 37,
              "g_symbol" -> "bar i",
              "h_index" -> 3,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n14",
        "subgroup" -> <|"double_class" -> "S6b", "index" -> 12, "order" -> 6, "symbol" -> "S_6b"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 19, 18, 36, 37, 63, 62},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 36,
                "g_symbol" -> "i",
                "h_index" -> 4,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {
                  <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {
                  <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {
                  <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {
                  <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {
                  <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {
                  <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/5/subduction"
          |>
        },
        "class_size" -> 9,
        "elements" -> {0, 1, 18, 19, 36, 37, 62, 63},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 18, 19, 36, 37, 62, 63},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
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
                "N" -> 2,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2h", "index" -> 9, "order" -> 8, "symbol" -> "2C_2h"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/5/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 6, 11, 14, 16, 13, 8, 5},
          "setting" -> {
            <|
              "g_class" -> "bC9",
              "g_index" -> 3,
              "g_symbol" -> "bar C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n16",
        "subgroup" -> <|"double_class" -> "C9", "index" -> 8, "order" -> 9, "symbol" -> "C_9"|>,
        "transversal" -> {0, 1, 18, 19, 36, 37, 54, 55}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 10, 11, 12, 13, 19, 18, 25, 24, 31, 30},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C3",
                "g_index" -> 10,
                "g_symbol" -> "C_3",
                "h_index" -> 2,
                "h_symbol" -> "C_3"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 6,
                "h_symbol" -> "C_2"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/6/subduction"
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C3",
              "g_index" -> 10,
              "g_symbol" -> "C_3",
              "h_index" -> 2,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
              "g_symbol" -> "C_2",
              "h_index" -> 6,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D3", "index" -> 6, "order" -> 12, "symbol" -> "2D_3"|>,
        "transversal" -> {0, 2, 4, 36, 38, 40},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/6/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C3",
              "g_index" -> 10,
              "g_symbol" -> "C_3",
              "h_index" -> 2,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 6,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A3hg",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "A3hg", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A3hu",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "A3hu", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A3hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A3hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2S6", "index" -> 6, "order" -> 12, "symbol" -> "2S_6"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/7/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 10, 11, 12, 13, 55, 54, 61, 60, 67, 66},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C3",
                "g_index" -> 10,
                "g_symbol" -> "C_3",
                "h_index" -> 2,
                "h_symbol" -> "C_3"
              |>,
              <|
                "g_class" -> "bsd",
                "g_index" -> 55,
                "g_symbol" -> "bar sigma_d",
                "h_index" -> 6,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3h",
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
                    "irrep" -> "2E3h",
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
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 5/36], "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 11/36], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3h",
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
                    "irrep" -> "2E3h",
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
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3h", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 5/36], "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/36], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/8/subduction"
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
        "id" -> "n15",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C3",
              "g_index" -> 10,
              "g_symbol" -> "C_3",
              "h_index" -> 2,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 54,
              "g_symbol" -> "sigma_d",
              "h_index" -> 6,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3h",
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
                "irrep" -> "2E3h",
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
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 5/36], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/36], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3h",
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
                "irrep" -> "2E3h",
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
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 5/36], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 11/36], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C3v", "index" -> 6, "order" -> 12, "symbol" -> "2C_3v"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/8/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "id" -> "n16",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 16, 17, 12, 13, 8, 9, 4, 5},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C9",
              "g_index" -> 2,
              "g_symbol" -> "C_9",
              "h_index" -> 2,
              "h_symbol" -> "C_9"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E5h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E7h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E5h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E7h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A9h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C9", "index" -> 4, "order" -> 18, "symbol" -> "2C_9"|>,
        "transversal" -> {0, 18, 36, 54},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/9/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53},
        "id" -> "n17",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 6, 11, 14, 16, 13, 8, 5, 36, 38, 43, 46, 51, 53, 48, 45, 40},
          "setting" -> {
            <|
              "g_class" -> "bC9",
              "g_index" -> 3,
              "g_symbol" -> "bar C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 9,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n21",
        "subgroup" -> <|"double_class" -> "S18", "index" -> 4, "order" -> 18, "symbol" -> "S_18"|>,
        "transversal" -> {0, 1, 18, 19}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52},
        "id" -> "n18",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 6, 11, 14, 16, 13, 8, 5, 37, 39, 42, 47, 50, 52, 49, 44, 41},
          "setting" -> {
            <|
              "g_class" -> "bC9",
              "g_index" -> 3,
              "g_symbol" -> "bar C_9",
              "h_index" -> 1,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "bi",
              "g_index" -> 37,
              "g_symbol" -> "bar i",
              "h_index" -> 9,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "preimage_node" -> "n21",
        "subgroup" -> <|"double_class" -> "S18b", "index" -> 4, "order" -> 18, "symbol" -> "S_18b"|>,
        "transversal" -> {0, 1, 18, 19}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 10, 11, 12, 13, 19, 18, 25, 24, 31, 30, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C3",
                "g_index" -> 10,
                "g_symbol" -> "C_3",
                "h_index" -> 2,
                "h_symbol" -> "C_3"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 6,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 36,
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
                    "irrep" -> "E1hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E3hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {
                  <|"irrep" -> "1E3hg", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3hg", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E3hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E3hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "1E3hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>,
                  <|
                    "N" -> 2,
                    "irrep" -> "2E3hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {
                  <|"irrep" -> "1E3hu", "multiplicity" -> 1|>,
                  <|"irrep" -> "2E3hu", "multiplicity" -> 1|>
                }
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E3hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E3hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E3hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E3hu", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/10/subduction"
          |>
        },
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
        "id" -> "n19",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 57, 56, 63, 62, 69, 68},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C3",
              "g_index" -> 10,
              "g_symbol" -> "C_3",
              "h_index" -> 2,
              "h_symbol" -> "C_3"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
              "g_symbol" -> "C_2",
              "h_index" -> 6,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 12,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 24,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E3hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E3hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E3hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E3hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D3d", "index" -> 3, "order" -> 24, "symbol" -> "2D_3d"|>,
        "transversal" -> {0, 2, 4},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/10/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C9",
                "g_index" -> 2,
                "g_symbol" -> "C_9",
                "h_index" -> 2,
                "h_symbol" -> "C_9"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 18,
                "h_symbol" -> "C_2"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/11/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "id" -> "n20",
        "monomorphism" -> <|
          "count" -> 36,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C9",
              "g_index" -> 2,
              "g_symbol" -> "C_9",
              "h_index" -> 2,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
              "g_symbol" -> "C_2",
              "h_index" -> 18,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D9", "index" -> 2, "order" -> 36, "symbol" -> "2D_9"|>,
        "transversal" -> {0, 36},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/11/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
        "id" -> "n21",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 16, 17, 12, 13, 8, 9, 4, 5, 36, 37, 38, 39, 42, 43, 46, 47, 50, 51, 52, 53, 48, 49, 44, 45, 40, 41},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C9",
              "g_index" -> 2,
              "g_symbol" -> "C_9",
              "h_index" -> 2,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 18,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {
              <|"irrep" -> "1E3hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {
              <|"irrep" -> "1E5hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E7hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {
              <|"irrep" -> "1E7hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7hg", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "A9hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "A9hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {
              <|"irrep" -> "1E3hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {
              <|"irrep" -> "1E5hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E7hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {
              <|"irrep" -> "1E7hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7hu", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "A9hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A9hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "A9hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2S18", "index" -> 2, "order" -> 36, "symbol" -> "2S_18"|>,
        "transversal" -> {0, 18},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/12/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 55, 54, 57, 56, 59, 58, 61, 60, 63, 62, 65, 64, 67, 66, 69, 68, 71, 70},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C9",
                "g_index" -> 2,
                "g_symbol" -> "C_9",
                "h_index" -> 2,
                "h_symbol" -> "C_9"
              |>,
              <|
                "g_class" -> "bsd",
                "g_index" -> 55,
                "g_symbol" -> "bar sigma_d",
                "h_index" -> 18,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 11/36], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|
                        "mu" -> 2,
                        "terms" -> {<|"e" -> (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), "i" -> 2|>}
                      |>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/36], "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/13/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71},
        "id" -> "n22",
        "monomorphism" -> <|
          "count" -> 36,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C9",
              "g_index" -> 2,
              "g_symbol" -> "C_9",
              "h_index" -> 2,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 54,
              "g_symbol" -> "sigma_d",
              "h_index" -> 18,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/36], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1 Exp[2 Pi I 11/36], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C9v", "index" -> 2, "order" -> 36, "symbol" -> "2C_9v"|>,
        "transversal" -> {0, 18},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/13/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {
              0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              19,
              18,
              21,
              20,
              23,
              22,
              25,
              24,
              27,
              26,
              29,
              28,
              31,
              30,
              33,
              32,
              35,
              34,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              55,
              54,
              57,
              56,
              59,
              58,
              61,
              60,
              63,
              62,
              65,
              64,
              67,
              66,
              69,
              68,
              71,
              70
            },
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C9",
                "g_index" -> 2,
                "g_symbol" -> "C_9",
                "h_index" -> 2,
                "h_symbol" -> "C_9"
              |>,
              <|
                "g_class" -> "bC2",
                "g_index" -> 19,
                "g_symbol" -> "bar C_2",
                "h_index" -> 18,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 36,
                "g_symbol" -> "i",
                "h_index" -> 36,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hg",
                "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hg",
                "terms" -> {<|"irrep" -> "E3hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hg",
                "terms" -> {<|"irrep" -> "E5hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hg",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hg",
                "terms" -> {<|"irrep" -> "E7hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "2E9hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "1E9hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1hu",
                "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3hu",
                "terms" -> {<|"irrep" -> "E3hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5hu",
                "terms" -> {<|"irrep" -> "E5hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hu",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7hu",
                "terms" -> {<|"irrep" -> "E7hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E9hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "2E9hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E9hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "1E9hu", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/14/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {
          0,
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8,
          9,
          10,
          11,
          12,
          13,
          14,
          15,
          16,
          17,
          18,
          19,
          20,
          21,
          22,
          23,
          24,
          25,
          26,
          27,
          28,
          29,
          30,
          31,
          32,
          33,
          34,
          35,
          36,
          37,
          38,
          39,
          40,
          41,
          42,
          43,
          44,
          45,
          46,
          47,
          48,
          49,
          50,
          51,
          52,
          53,
          54,
          55,
          56,
          57,
          58,
          59,
          60,
          61,
          62,
          63,
          64,
          65,
          66,
          67,
          68,
          69,
          70,
          71
        },
        "id" -> "n23",
        "monomorphism" -> <|
          "count" -> 36,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C9",
              "g_index" -> 2,
              "g_symbol" -> "C_9",
              "h_index" -> 2,
              "h_symbol" -> "C_9"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 18,
              "g_symbol" -> "C_2",
              "h_index" -> 18,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 36,
              "g_symbol" -> "i",
              "h_index" -> 36,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 72,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hg",
            "terms" -> {<|"irrep" -> "E1hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hg",
            "terms" -> {<|"irrep" -> "E3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hg",
            "terms" -> {<|"irrep" -> "E5hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hg",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hg",
            "terms" -> {<|"irrep" -> "E7hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "1E9hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "2E9hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1hu",
            "terms" -> {<|"irrep" -> "E1hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3hu",
            "terms" -> {<|"irrep" -> "E3hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5hu",
            "terms" -> {<|"irrep" -> "E5hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hu",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7hu",
            "terms" -> {<|"irrep" -> "E7hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "1E9hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E9hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "2E9hu", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D9d", "index" -> 1, "order" -> 72, "symbol" -> "2D_9d"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/D9d#/subduction_embeddings/embeddings/14/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 9
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2D_9d/standard"|>,
    "integer_J" -> "rotation/D9d#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "1E9hg" -> 1,
          "1E9hu" -> 0,
          "2E9hg" -> 1,
          "2E9hu" -> 0,
          "E1hg" -> 2,
          "E1hu" -> 0,
          "E3hg" -> 2,
          "E3hu" -> 0,
          "E5hg" -> 2,
          "E5hu" -> 0,
          "E7hg" -> 2,
          "E7hu" -> 0
        |>,
        "residues" -> {
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 0,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 1,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 1,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 2,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 2,
            "E1hu" -> 0,
            "E3hg" -> 2,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>
        },
        "table" -> {
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 0,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 1,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 1,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 1,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 1,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 1,
            "E1hu" -> 0,
            "E3hg" -> 2,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 2,
            "E1hu" -> 0,
            "E3hg" -> 2,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 2,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 2,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 3,
            "E5hu" -> 0,
            "E7hg" -> 2,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 3,
            "E5hu" -> 0,
            "E7hg" -> 3,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 3,
            "E5hu" -> 0,
            "E7hg" -> 3,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 3,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 3,
            "E3hu" -> 0,
            "E5hg" -> 4,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 3,
            "E1hu" -> 0,
            "E3hg" -> 4,
            "E3hu" -> 0,
            "E5hg" -> 4,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 4,
            "E1hu" -> 0,
            "E3hg" -> 4,
            "E3hu" -> 0,
            "E5hg" -> 4,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 5,
            "E1hu" -> 0,
            "E3hg" -> 4,
            "E3hu" -> 0,
            "E5hg" -> 4,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 5,
            "E1hu" -> 0,
            "E3hg" -> 5,
            "E3hu" -> 0,
            "E5hg" -> 4,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0,
            "E1hg" -> 5,
            "E1hu" -> 0,
            "E3hg" -> 5,
            "E3hu" -> 0,
            "E5hg" -> 5,
            "E5hu" -> 0,
            "E7hg" -> 4,
            "E7hu" -> 0
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "1E9hg" -> 0,
          "1E9hu" -> 1,
          "2E9hg" -> 0,
          "2E9hu" -> 1,
          "E1hg" -> 0,
          "E1hu" -> 2,
          "E3hg" -> 0,
          "E3hu" -> 2,
          "E5hg" -> 0,
          "E5hu" -> 2,
          "E7hg" -> 0,
          "E7hu" -> 2
        |>,
        "residues" -> {
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 1
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 1
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 2,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 2,
            "E3hg" -> 0,
            "E3hu" -> 2,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>
        },
        "table" -> {
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 0,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 0,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 0
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 1
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 1
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 1,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 1,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 1,
            "E3hg" -> 0,
            "E3hu" -> 2,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 2,
            "E3hg" -> 0,
            "E3hu" -> 2,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 2,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 2,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 3,
            "E7hg" -> 0,
            "E7hu" -> 2
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 3,
            "E7hg" -> 0,
            "E7hu" -> 3
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 3,
            "E7hg" -> 0,
            "E7hu" -> 3
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 3,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 3,
            "E5hg" -> 0,
            "E5hu" -> 4,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 3,
            "E3hg" -> 0,
            "E3hu" -> 4,
            "E5hg" -> 0,
            "E5hu" -> 4,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 4,
            "E3hg" -> 0,
            "E3hu" -> 4,
            "E5hg" -> 0,
            "E5hu" -> 4,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 5,
            "E3hg" -> 0,
            "E3hu" -> 4,
            "E5hg" -> 0,
            "E5hu" -> 4,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 5,
            "E3hg" -> 0,
            "E3hu" -> 5,
            "E5hg" -> 0,
            "E5hu" -> 4,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>,
          <|
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2,
            "E1hg" -> 0,
            "E1hu" -> 5,
            "E3hg" -> 0,
            "E3hu" -> 5,
            "E5hg" -> 0,
            "E5hu" -> 5,
            "E7hg" -> 0,
            "E7hu" -> 4
          |>
        }
      |>
    |>,
    "period" -> 9,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 24,
      "double_classes_by_order" -> <|
        "1" -> 1,
        "12" -> 3,
        "18" -> 3,
        "2" -> 3,
        "24" -> 1,
        "3" -> 1,
        "36" -> 3,
        "4" -> 3,
        "6" -> 3,
        "72" -> 1,
        "8" -> 1,
        "9" -> 1
      |>,
      "g_classes" -> 24,
      "g_classes_by_order" -> <|
        "1" -> 1,
        "12" -> 3,
        "18" -> 3,
        "2" -> 3,
        "24" -> 1,
        "3" -> 1,
        "36" -> 3,
        "4" -> 3,
        "6" -> 3,
        "72" -> 1,
        "8" -> 1,
        "9" -> 1
      |>,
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
          "upper_elements" -> {0, 1}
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
          "upper_elements" -> {0, 36}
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
          "upper_elements" -> {0, 37}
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
          "upper_elements" -> {0, 11, 13}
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
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 18, 19}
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
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 36, 37}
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
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 54, 55}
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
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13}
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
          "lower_elements" -> {0, 36},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 1, 36, 37}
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
          "lower_elements" -> {0, 36},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 11, 13, 36, 43, 45}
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
          "lower_elements" -> {0, 37},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar i"},
          "upper_elements" -> {0, 1, 36, 37}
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
          "lower_elements" -> {0, 37},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar i"},
          "upper_elements" -> {0, 11, 13, 37, 42, 44}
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
          "lower_elements" -> {0, 11, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13}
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
          "lower_elements" -> {0, 11, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2"},
          "upper_elements" -> {0, 11, 13, 36, 43, 45}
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
          "lower_elements" -> {0, 11, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2"},
          "upper_elements" -> {0, 11, 13, 37, 42, 44}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n04",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 11, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16}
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
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 62, 63}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n05",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31}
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
          "lower_elements" -> {0, 1, 36, 37},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>
          },
          "lower_symbols" -> {"E", "bar E", "i", "bar i"},
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 62, 63}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n06",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 36, 37},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>
          },
          "lower_symbols" -> {"E", "bar E", "i", "bar i"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 6,
          "conjugator_symbol" -> "C_9^2",
          "lower_elements" -> {0, 1, 62, 63},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 62, 63}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n07",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 54, 55},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67}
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
          "lower_elements" -> {0, 1, 10, 11, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_3", "bar C_3", "C_3^2", "bar C_3^2"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31}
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
          "lower_elements" -> {0, 1, 10, 11, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_3", "bar C_3", "C_3^2", "bar C_3^2"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_3", "bar C_3", "C_3^2", "bar C_3^2"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n08",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_3", "bar C_3", "C_3^2", "bar C_3^2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n09",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 11, 13, 36, 43, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2", "i", "bar S_6", "bar S_6^5"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n09",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 11, 13, 36, 43, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2", "i", "bar S_6", "bar S_6^5"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n10",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 11, 13, 37, 42, 44},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2", "bar i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n10",
        "upper" -> "n18",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 11, 13, 37, 42, 44},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_3", "bar C_3^2", "bar i", "S_6", "S_6^5"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n11",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 36, 37, 62, 63},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "i", "bar i", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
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
          "lower_symbols" -> {"E", "bar C_9", "bar C_9^8", "C_9^2", "C_9^7", "bar C_3", "bar C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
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
          "lower_symbols" -> {"E", "bar C_9", "bar C_9^8", "C_9^2", "C_9^7", "bar C_3", "bar C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n18",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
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
          "lower_symbols" -> {"E", "bar C_9", "bar C_9^8", "C_9^2", "C_9^7", "bar C_3", "bar C_3^2", "C_9^4", "C_9^5"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n13",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n13",
        "upper" -> "n20",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n14",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "i",
            "bar i",
            "S_6",
            "bar S_6",
            "S_6^5",
            "bar S_6^5"
          },
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n14",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "i",
            "bar i",
            "S_6",
            "bar S_6",
            "S_6^5",
            "bar S_6^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n15",
        "upper" -> "n19",
        "witness" -> <|
          "conjugator" -> 4,
          "conjugator_symbol" -> "C_9^8",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 56, 57, 62, 63, 68, 69},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d"
          },
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n15",
        "upper" -> "n22",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n20",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n22",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n17",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53},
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
          "lower_symbols" -> {
            "E",
            "bar C_9",
            "bar C_9^8",
            "C_9^2",
            "C_9^7",
            "bar C_3",
            "bar C_3^2",
            "C_9^4",
            "C_9^5",
            "i",
            "S_18",
            "S_18^17",
            "bar S_6",
            "bar S_6^5",
            "S_18^5",
            "S_18^13",
            "bar S_18^7",
            "bar S_18^11"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n18",
        "upper" -> "n21",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52},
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
          "lower_symbols" -> {
            "E",
            "bar C_9",
            "bar C_9^8",
            "C_9^2",
            "C_9^7",
            "bar C_3",
            "bar C_3^2",
            "C_9^4",
            "C_9^5",
            "bar i",
            "bar S_18",
            "bar S_18^17",
            "S_6",
            "S_6^5",
            "bar S_18^5",
            "bar S_18^13",
            "S_18^7",
            "S_18^11"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n19",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "axis"
            |>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "i",
            "bar i",
            "S_6",
            "bar S_6",
            "S_6^5",
            "bar S_6^5",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d"
          },
          "upper_elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n20",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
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
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n21",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5",
            "i",
            "bar i",
            "S_18",
            "bar S_18",
            "S_18^17",
            "bar S_18^17",
            "S_6",
            "bar S_6",
            "S_6^5",
            "bar S_6^5",
            "S_18^5",
            "bar S_18^5",
            "S_18^13",
            "bar S_18^13",
            "S_18^7",
            "bar S_18^7",
            "S_18^11",
            "bar S_18^11"
          },
          "upper_elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n22",
        "upper" -> "n23",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_9",
            "bar C_9",
            "C_9^8",
            "bar C_9^8",
            "C_9^2",
            "bar C_9^2",
            "C_9^7",
            "bar C_9^7",
            "C_3",
            "bar C_3",
            "C_3^2",
            "bar C_3^2",
            "C_9^4",
            "bar C_9^4",
            "C_9^5",
            "bar C_9^5",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d",
            "sigma_d",
            "bar sigma_d"
          },
          "upper_elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          }
        |>
      |>
    },
    "nodes" -> {
      <|
        "centralizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "class_size" -> 1,
        "double_class" -> "C1",
        "double_symbol" -> "C_1",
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
        "index" -> 72,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 1
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C1",
        "double_symbol" -> "2C_1",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1}|>},
          "representative" -> <|
            "class_ids" -> {"E", "bE"},
            "elements" -> {0, 1},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "bar E"}
          |>
        |>,
        "id" -> "n01",
        "index" -> 36,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "class_size" -> 1,
        "double_class" -> "S2",
        "double_symbol" -> "C_i",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 36}|>},
          "representative" -> <|
            "class_ids" -> {"E", "i"},
            "elements" -> {0, 36},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "i"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 36,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "class_size" -> 1,
        "double_class" -> "S2b",
        "double_symbol" -> "C_ib",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 37}|>},
          "representative" -> <|
            "class_ids" -> {"E", "bi"},
            "elements" -> {0, 37},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "bar i"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 36,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "C3",
        "double_symbol" -> "C_3",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 11, 13}|>},
          "representative" -> <|
            "class_ids" -> {"E", "bC3"},
            "elements" -> {0, 11, 13},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar C_3", "bar C_3^2"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 24,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 3
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 62, 63}, "node" -> "n11"|>,
        "class_size" -> 9,
        "double_class" -> "2C2",
        "double_symbol" -> "2C_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 18, 19}|>,
            <|"conjugator" -> 16, "conjugator_symbol" -> "C_9^5", "elements" -> {0, 1, 20, 21}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_9", "elements" -> {0, 1, 22, 23}|>,
            <|"conjugator" -> 12, "conjugator_symbol" -> "C_3^2", "elements" -> {0, 1, 24, 25}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_9^2", "elements" -> {0, 1, 26, 27}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_9^7", "elements" -> {0, 1, 28, 29}|>,
            <|"conjugator" -> 10, "conjugator_symbol" -> "C_3", "elements" -> {0, 1, 30, 31}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_9^8", "elements" -> {0, 1, 32, 33}|>,
            <|"conjugator" -> 14, "conjugator_symbol" -> "C_9^4", "elements" -> {0, 1, 34, 35}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "elements" -> {0, 1, 18, 19},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 62, 63}, "node" -> "n11"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S2",
        "double_symbol" -> "2C_i",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 36, 37}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "bi", "i"},
            "elements" -> {0, 1, 36, 37},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>
            },
            "symbols" -> {"E", "bar E", "i", "bar i"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 18,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 28, 29, 36, 37, 54, 55}, "node" -> "n11"|>,
        "class_size" -> 9,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 54, 55}|>,
            <|"conjugator" -> 16, "conjugator_symbol" -> "C_9^5", "elements" -> {0, 1, 56, 57}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_9", "elements" -> {0, 1, 58, 59}|>,
            <|"conjugator" -> 12, "conjugator_symbol" -> "C_3^2", "elements" -> {0, 1, 60, 61}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_9^2", "elements" -> {0, 1, 62, 63}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_9^7", "elements" -> {0, 1, 64, 65}|>,
            <|"conjugator" -> 10, "conjugator_symbol" -> "C_3", "elements" -> {0, 1, 66, 67}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_9^8", "elements" -> {0, 1, 68, 69}|>,
            <|"conjugator" -> 14, "conjugator_symbol" -> "C_9^4", "elements" -> {0, 1, 70, 71}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "bsd", "sd"},
            "elements" -> {0, 1, 54, 55},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 28, 29, 36, 37, 54, 55}, "node" -> "n11"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C3",
        "double_symbol" -> "2C_3",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "bC3", "bE"},
            "elements" -> {0, 1, 10, 11, 12, 13},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_3", "bar C_3", "C_3^2", "bar C_3^2"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "S6",
        "double_symbol" -> "S_6",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 11, 13, 36, 43, 45}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bC3", "bS6", "i"},
            "elements" -> {0, 11, 13, 36, 43, 45},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar C_3", "bar C_3^2", "i", "bar S_6", "bar S_6^5"}
          |>
        |>,
        "id" -> "n09",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "S6b",
        "double_symbol" -> "S_6b",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 11, 13, 37, 42, 44}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"E", "S6", "bC3", "bi"},
            "elements" -> {0, 11, 13, 37, 42, 44},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar C_3", "bar C_3^2", "bar i", "S_6", "S_6^5"}
          |>
        |>,
        "id" -> "n10",
        "index" -> 12,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 62, 63}, "node" -> "n11"|>,
        "class_size" -> 9,
        "double_class" -> "2C2h",
        "double_symbol" -> "2C_2h",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 36, 37, 62, 63}
            |>,
            <|
              "conjugator" -> 16,
              "conjugator_symbol" -> "C_9^5",
              "elements" -> {0, 1, 20, 21, 36, 37, 64, 65}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 22, 23, 36, 37, 66, 67}
            |>,
            <|
              "conjugator" -> 12,
              "conjugator_symbol" -> "C_3^2",
              "elements" -> {0, 1, 24, 25, 36, 37, 68, 69}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_9^2",
              "elements" -> {0, 1, 26, 27, 36, 37, 70, 71}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_9^7",
              "elements" -> {0, 1, 28, 29, 36, 37, 54, 55}
            |>,
            <|
              "conjugator" -> 10,
              "conjugator_symbol" -> "C_3",
              "elements" -> {0, 1, 30, 31, 36, 37, 56, 57}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 32, 33, 36, 37, 58, 59}
            |>,
            <|
              "conjugator" -> 14,
              "conjugator_symbol" -> "C_9^4",
              "elements" -> {0, 1, 34, 35, 36, 37, 60, 61}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE", "bi", "bsd", "i", "sd"},
            "elements" -> {0, 1, 18, 19, 36, 37, 62, 63},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "i", "bar i", "sigma_d", "bar sigma_d"}
          |>
        |>,
        "id" -> "n11",
        "index" -> 9,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 62, 63}, "node" -> "n11"|>,
        "normalizer_order" -> 8,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "C9",
        "double_symbol" -> "C_9",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C92", "C94", "E", "bC3", "bC9"},
            "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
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
            "symbols" -> {"E", "bar C_9", "bar C_9^8", "C_9^2", "C_9^7", "bar C_3", "bar C_3^2", "C_9^4", "C_9^5"}
          |>
        |>,
        "id" -> "n12",
        "index" -> 8,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 9
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 3,
        "double_class" -> "2D3",
        "double_symbol" -> "2D_3",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 10, 11, 12, 13, 20, 21, 26, 27, 32, 33}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 10, 11, 12, 13, 22, 23, 28, 29, 34, 35}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "E", "bC2", "bC3", "bE"},
            "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2"
            }
          |>
        |>,
        "id" -> "n13",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
          "node" -> "n19"
        |>,
        "normalizer_order" -> 24,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S6",
        "double_symbol" -> "2S_6",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "S6", "bC3", "bE", "bS6", "bi", "i"},
            "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 42, 43, 44, 45},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "i",
              "bar i",
              "S_6",
              "bar S_6",
              "S_6^5",
              "bar S_6^5"
            }
          |>
        |>,
        "id" -> "n14",
        "index" -> 6,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 3,
        "double_class" -> "2C3v",
        "double_symbol" -> "2C_3v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 10, 11, 12, 13, 56, 57, 62, 63, 68, 69}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 10, 11, 12, 13, 58, 59, 64, 65, 70, 71}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "bC3", "bE", "bsd", "sd"},
            "elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n15",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 22, 23, 28, 29, 34, 35, 36, 37, 42, 43, 44, 45, 54, 55, 60, 61, 66, 67},
          "node" -> "n19"
        |>,
        "normalizer_order" -> 24,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C9",
        "double_symbol" -> "2C_9",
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
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
            "poles" -> {
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_9",
              "bar C_9",
              "C_9^8",
              "bar C_9^8",
              "C_9^2",
              "bar C_9^2",
              "C_9^7",
              "bar C_9^7",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_9^4",
              "bar C_9^4",
              "C_9^5",
              "bar C_9^5"
            }
          |>
        |>,
        "id" -> "n16",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "S18",
        "double_symbol" -> "S_18",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C92", "C94", "E", "S18", "S185", "bC3", "bC9", "bS187", "bS6", "i"},
            "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 36, 38, 40, 43, 45, 46, 48, 51, 53},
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
            "symbols" -> {
              "E",
              "bar C_9",
              "bar C_9^8",
              "C_9^2",
              "C_9^7",
              "bar C_3",
              "bar C_3^2",
              "C_9^4",
              "C_9^5",
              "i",
              "S_18",
              "S_18^17",
              "bar S_6",
              "bar S_6^5",
              "S_18^5",
              "S_18^13",
              "bar S_18^7",
              "bar S_18^11"
            }
          |>
        |>,
        "id" -> "n17",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "S18b",
        "double_symbol" -> "S_18b",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C92", "C94", "E", "S187", "S6", "bC3", "bC9", "bS18", "bS185", "bi"},
            "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 37, 39, 41, 42, 44, 47, 49, 50, 52},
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
            "symbols" -> {
              "E",
              "bar C_9",
              "bar C_9^8",
              "C_9^2",
              "C_9^7",
              "bar C_3",
              "bar C_3^2",
              "C_9^4",
              "C_9^5",
              "bar i",
              "bar S_18",
              "bar S_18^17",
              "S_6",
              "S_6^5",
              "bar S_18^5",
              "bar S_18^13",
              "S_18^7",
              "S_18^11"
            }
          |>
        |>,
        "id" -> "n18",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 3,
        "double_class" -> "2D3d",
        "double_symbol" -> "2D_3d",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 10, 11, 12, 13, 20, 21, 26, 27, 32, 33, 36, 37, 42, 43, 44, 45, 58, 59, 64, 65, 70, 71}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 10, 11, 12, 13, 22, 23, 28, 29, 34, 35, 36, 37, 42, 43, 44, 45, 54, 55, 60, 61, 66, 67}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "E", "S6", "bC2", "bC3", "bE", "bS6", "bi", "bsd", "i", "sd"},
            "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "axis"
              |>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "i",
              "bar i",
              "S_6",
              "bar S_6",
              "S_6^5",
              "bar S_6^5",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n19",
        "index" -> 3,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 42, 43, 44, 45, 56, 57, 62, 63, 68, 69},
          "node" -> "n19"
        |>,
        "normalizer_order" -> 24,
        "order" -> 24
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 1,
        "double_class" -> "2D9",
        "double_symbol" -> "2D_9",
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
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E", "bC2", "bC3", "bC9", "bC92", "bC94", "bE"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
            "poles" -> {
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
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
              "bar E",
              "C_9",
              "bar C_9",
              "C_9^8",
              "bar C_9^8",
              "C_9^2",
              "bar C_9^2",
              "C_9^7",
              "bar C_9^7",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_9^4",
              "bar C_9^4",
              "C_9^5",
              "bar C_9^5",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2"
            }
          |>
        |>,
        "id" -> "n20",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n21"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S18",
        "double_symbol" -> "2S_18",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C3",
              "C9",
              "C92",
              "C94",
              "E",
              "S18",
              "S185",
              "S187",
              "S6",
              "bC3",
              "bC9",
              "bC92",
              "bC94",
              "bE",
              "bS18",
              "bS185",
              "bS187",
              "bS6",
              "bi",
              "i"
            },
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
            "poles" -> {
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_9",
              "bar C_9",
              "C_9^8",
              "bar C_9^8",
              "C_9^2",
              "bar C_9^2",
              "C_9^7",
              "bar C_9^7",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_9^4",
              "bar C_9^4",
              "C_9^5",
              "bar C_9^5",
              "i",
              "bar i",
              "S_18",
              "bar S_18",
              "S_18^17",
              "bar S_18^17",
              "S_6",
              "bar S_6",
              "S_6^5",
              "bar S_6^5",
              "S_18^5",
              "bar S_18^5",
              "S_18^13",
              "bar S_18^13",
              "S_18^7",
              "bar S_18^7",
              "S_18^11",
              "bar S_18^11"
            }
          |>
        |>,
        "id" -> "n21",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 1,
        "double_class" -> "2C9v",
        "double_symbol" -> "2C_9v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE", "bsd", "sd"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71},
            "poles" -> {
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_9",
              "bar C_9",
              "C_9^8",
              "bar C_9^8",
              "C_9^2",
              "bar C_9^2",
              "C_9^7",
              "bar C_9^7",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_9^4",
              "bar C_9^4",
              "C_9^5",
              "bar C_9^5",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n22",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 36, 37}, "node" -> "n06"|>,
        "class_size" -> 1,
        "double_class" -> "2D9d",
        "double_symbol" -> "2D_9d",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {
                0,
                1,
                2,
                3,
                4,
                5,
                6,
                7,
                8,
                9,
                10,
                11,
                12,
                13,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                22,
                23,
                24,
                25,
                26,
                27,
                28,
                29,
                30,
                31,
                32,
                33,
                34,
                35,
                36,
                37,
                38,
                39,
                40,
                41,
                42,
                43,
                44,
                45,
                46,
                47,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                56,
                57,
                58,
                59,
                60,
                61,
                62,
                63,
                64,
                65,
                66,
                67,
                68,
                69,
                70,
                71
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C2",
              "C3",
              "C9",
              "C92",
              "C94",
              "E",
              "S18",
              "S185",
              "S187",
              "S6",
              "bC2",
              "bC3",
              "bC9",
              "bC92",
              "bC94",
              "bE",
              "bS18",
              "bS185",
              "bS187",
              "bS6",
              "bi",
              "bsd",
              "i",
              "sd"
            },
            "elements" -> {
              0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71
            },
            "poles" -> {
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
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
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (-1 Exp[2 Pi I/12] + 1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I/36] + -1/2 Exp[2 Pi I 5/36] + 1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (-1/2 Exp[2 Pi I 7/36] + 1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(1/2), (Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_9",
              "bar C_9",
              "C_9^8",
              "bar C_9^8",
              "C_9^2",
              "bar C_9^2",
              "C_9^7",
              "bar C_9^7",
              "C_3",
              "bar C_3",
              "C_3^2",
              "bar C_3^2",
              "C_9^4",
              "bar C_9^4",
              "C_9^5",
              "bar C_9^5",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "i",
              "bar i",
              "S_18",
              "bar S_18",
              "S_18^17",
              "bar S_18^17",
              "S_6",
              "bar S_6",
              "S_6^5",
              "bar S_6^5",
              "S_18^5",
              "bar S_18^5",
              "S_18^13",
              "bar S_18^13",
              "S_18^7",
              "bar S_18^7",
              "S_18^11",
              "bar S_18^11",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n23",
        "index" -> 1,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
            44,
            45,
            46,
            47,
            48,
            49,
            50,
            51,
            52,
            53,
            54,
            55,
            56,
            57,
            58,
            59,
            60,
            61,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71
          },
          "node" -> "n23"
        |>,
        "normalizer_order" -> 72,
        "order" -> 72
      |>
    }
  |>,
  "vector_series" -> {
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 8, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 8, "1,3" -> 11, "2,1" -> 8, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 8, "2,1" -> 0, "2,2" -> 10, "3,1" -> 8|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 5, "2,2" -> 10, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 5, "1,3" -> 8, "2,1" -> 5, "2,2" -> 10, "3,1" -> 8|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E3hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
        |>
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
      "level" -> "E5hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1}
        |>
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
      "level" -> "E7hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
        |>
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
      "level" -> "1E9hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E9hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 8, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 8, "1,3" -> 11, "2,1" -> 8, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E1hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 0, "1,3" -> 8, "2,1" -> 0, "2,2" -> 10, "3,1" -> 8|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 5, "2,2" -> 10, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 5, "1,3" -> 8, "2,1" -> 5, "2,2" -> 10, "3,1" -> 8|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E3hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
        |>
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
      "level" -> "E5hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1}
        |>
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
      "level" -> "E7hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1}
        |>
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
      "level" -> "1E9hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E9hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 18}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 0, "1,3" -> 11, "2,1" -> 0, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 8, "2,2" -> 14, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 5, "1,2" -> 8, "1,3" -> 11, "2,1" -> 8, "2,2" -> 14, "3,1" -> 11|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(1/2)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 14, "1,2" -> 0, "1,3" -> 37, "2,1" -> 0, "2,2" -> 46, "3,1" -> 37|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 25, "2,2" -> 46, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 14, "1,2" -> 25, "1,3" -> 37, "2,1" -> 25, "2,2" -> 46, "3,1" -> 37|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(3/2)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 9}, "numerator" -> {2, 1, 1, 0, 0, 0, 1, 1, 2}|>,
        "polar" -> <|
          "denominator" -> {2, 2, 18},
          "numerator" -> {2, 0, 5, 0, 1, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 3, 0, 5}
        |>
      |>
    |>
  }
|>;
