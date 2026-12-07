(* 2D11h (2D_11h): data/json/2D11h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 25,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "E",
        "centralizer_order" -> 88,
        "display" -> "E",
        "element_order" -> 1,
        "id" -> "E",
        "inverse_class" -> "E",
        "label" -> "E",
        "power_map" -> "E",
        "power_maps" -> <|"11" -> "E", "2" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {0, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "E",
        "centralizer_order" -> 88,
        "display" -> "\\bar{E}",
        "element_order" -> 2,
        "id" -> "bE",
        "inverse_class" -> "bE",
        "label" -> "bar E",
        "power_map" -> "E",
        "power_maps" -> <|"11" -> "bE", "2" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {1, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C11",
        "centralizer_order" -> 44,
        "display" -> "2C_{11}",
        "element_order" -> 22,
        "id" -> "C11",
        "inverse_class" -> "C11",
        "label" -> "2C_11",
        "power_map" -> "C112",
        "power_maps" -> <|"11" -> "bE", "2" -> "C112"|>,
        "size" -> 2,
        "su2_turn" -> {1, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C11",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{C}_{11}",
        "element_order" -> 11,
        "id" -> "bC11",
        "inverse_class" -> "bC11",
        "label" -> "bar 2C_11",
        "power_map" -> "C112",
        "power_maps" -> <|"11" -> "E", "2" -> "C112"|>,
        "size" -> 2,
        "su2_turn" -> {12, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C112",
        "centralizer_order" -> 44,
        "display" -> "2C_{11}^{2}",
        "element_order" -> 11,
        "id" -> "C112",
        "inverse_class" -> "C112",
        "label" -> "2C_11^2",
        "power_map" -> "C114",
        "power_maps" -> <|"11" -> "E", "2" -> "C114"|>,
        "size" -> 2,
        "su2_turn" -> {2, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C112",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{C}_{11}^{2}",
        "element_order" -> 22,
        "id" -> "bC112",
        "inverse_class" -> "bC112",
        "label" -> "bar 2C_11^2",
        "power_map" -> "C114",
        "power_maps" -> <|"11" -> "bE", "2" -> "C114"|>,
        "size" -> 2,
        "su2_turn" -> {13, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C113",
        "centralizer_order" -> 44,
        "display" -> "2C_{11}^{3}",
        "element_order" -> 22,
        "id" -> "C113",
        "inverse_class" -> "C113",
        "label" -> "2C_11^3",
        "power_map" -> "bC115",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC115"|>,
        "size" -> 2,
        "su2_turn" -> {3, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C113",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{C}_{11}^{3}",
        "element_order" -> 11,
        "id" -> "bC113",
        "inverse_class" -> "bC113",
        "label" -> "bar 2C_11^3",
        "power_map" -> "bC115",
        "power_maps" -> <|"11" -> "E", "2" -> "bC115"|>,
        "size" -> 2,
        "su2_turn" -> {14, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C114",
        "centralizer_order" -> 44,
        "display" -> "2C_{11}^{4}",
        "element_order" -> 11,
        "id" -> "C114",
        "inverse_class" -> "C114",
        "label" -> "2C_11^4",
        "power_map" -> "bC113",
        "power_maps" -> <|"11" -> "E", "2" -> "bC113"|>,
        "size" -> 2,
        "su2_turn" -> {4, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C114",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{C}_{11}^{4}",
        "element_order" -> 22,
        "id" -> "bC114",
        "inverse_class" -> "bC114",
        "label" -> "bar 2C_11^4",
        "power_map" -> "bC113",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC113"|>,
        "size" -> 2,
        "su2_turn" -> {15, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C115",
        "centralizer_order" -> 44,
        "display" -> "2C_{11}^{5}",
        "element_order" -> 22,
        "id" -> "C115",
        "inverse_class" -> "C115",
        "label" -> "2C_11^5",
        "power_map" -> "bC11",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC11"|>,
        "size" -> 2,
        "su2_turn" -> {5, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C115",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{C}_{11}^{5}",
        "element_order" -> 11,
        "id" -> "bC115",
        "inverse_class" -> "bC115",
        "label" -> "bar 2C_11^5",
        "power_map" -> "bC11",
        "power_maps" -> <|"11" -> "E", "2" -> "bC11"|>,
        "size" -> 2,
        "su2_turn" -> {16, 11}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C2",
        "centralizer_order" -> 4,
        "display" -> "22C_{2}",
        "element_order" -> 4,
        "id" -> "C2",
        "inverse_class" -> "C2",
        "label" -> "22C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"11" -> "C2", "2" -> "bE"|>,
        "size" -> 22,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "sh",
        "centralizer_order" -> 44,
        "display" -> "2\\sigma_{h}",
        "element_order" -> 4,
        "id" -> "sh",
        "inverse_class" -> "sh",
        "label" -> "2sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"11" -> "sh", "2" -> "bE"|>,
        "size" -> 2,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S11",
        "centralizer_order" -> 44,
        "display" -> "2S_{11}",
        "element_order" -> 44,
        "id" -> "S11",
        "inverse_class" -> "S11",
        "label" -> "2S_11",
        "power_map" -> "bC112",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC112"|>,
        "size" -> 2,
        "su2_turn" -> {35, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S11",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{S}_{11}",
        "element_order" -> 44,
        "id" -> "bS11",
        "inverse_class" -> "bS11",
        "label" -> "bar 2S_11",
        "power_map" -> "bC112",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC112"|>,
        "size" -> 2,
        "su2_turn" -> {13, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S119",
        "centralizer_order" -> 44,
        "display" -> "2S_{11}^{9}",
        "element_order" -> 44,
        "id" -> "S119",
        "inverse_class" -> "S119",
        "label" -> "2S_11^9",
        "power_map" -> "bC114",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC114"|>,
        "size" -> 2,
        "su2_turn" -> {7, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S119",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{S}_{11}^{9}",
        "element_order" -> 44,
        "id" -> "bS119",
        "inverse_class" -> "bS119",
        "label" -> "bar 2S_11^9",
        "power_map" -> "bC114",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC114"|>,
        "size" -> 2,
        "su2_turn" -> {29, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S113",
        "centralizer_order" -> 44,
        "display" -> "2S_{11}^{3}",
        "element_order" -> 44,
        "id" -> "S113",
        "inverse_class" -> "S113",
        "label" -> "2S_11^3",
        "power_map" -> "C115",
        "power_maps" -> <|"11" -> "sh", "2" -> "C115"|>,
        "size" -> 2,
        "su2_turn" -> {39, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S113",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{S}_{11}^{3}",
        "element_order" -> 44,
        "id" -> "bS113",
        "inverse_class" -> "bS113",
        "label" -> "bar 2S_11^3",
        "power_map" -> "C115",
        "power_maps" -> <|"11" -> "sh", "2" -> "C115"|>,
        "size" -> 2,
        "su2_turn" -> {17, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S117",
        "centralizer_order" -> 44,
        "display" -> "2S_{11}^{7}",
        "element_order" -> 44,
        "id" -> "S117",
        "inverse_class" -> "S117",
        "label" -> "2S_11^7",
        "power_map" -> "C113",
        "power_maps" -> <|"11" -> "sh", "2" -> "C113"|>,
        "size" -> 2,
        "su2_turn" -> {3, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S117",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{S}_{11}^{7}",
        "element_order" -> 44,
        "id" -> "bS117",
        "inverse_class" -> "bS117",
        "label" -> "bar 2S_11^7",
        "power_map" -> "C113",
        "power_maps" -> <|"11" -> "sh", "2" -> "C113"|>,
        "size" -> 2,
        "su2_turn" -> {25, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S115",
        "centralizer_order" -> 44,
        "display" -> "2S_{11}^{5}",
        "element_order" -> 44,
        "id" -> "S115",
        "inverse_class" -> "S115",
        "label" -> "2S_11^5",
        "power_map" -> "C11",
        "power_maps" -> <|"11" -> "sh", "2" -> "C11"|>,
        "size" -> 2,
        "su2_turn" -> {43, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S115",
        "centralizer_order" -> 44,
        "display" -> "2\\bar{S}_{11}^{5}",
        "element_order" -> 44,
        "id" -> "bS115",
        "inverse_class" -> "bS115",
        "label" -> "bar 2S_11^5",
        "power_map" -> "C11",
        "power_maps" -> <|"11" -> "sh", "2" -> "C11"|>,
        "size" -> 2,
        "su2_turn" -> {21, 22}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "sv",
        "centralizer_order" -> 4,
        "display" -> "22\\sigma_{v}",
        "element_order" -> 4,
        "id" -> "sv",
        "inverse_class" -> "sv",
        "label" -> "22sigma_v",
        "power_map" -> "bE",
        "power_maps" -> <|"11" -> "sv", "2" -> "bE"|>,
        "size" -> 22,
        "su2_turn" -> {1, 2}
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          0,
          0,
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1/2}",
        "frobenius_schur" -> -1,
        "id" -> "E1h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_1/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}}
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
        "mulliken" -> "E_1/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          0,
          0,
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3/2}",
        "frobenius_schur" -> -1,
        "id" -> "E3h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_3/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}}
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
        "mulliken" -> "E_3/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          0,
          0,
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{5/2}",
        "frobenius_schur" -> -1,
        "id" -> "E5h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_5/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}}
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
        "mulliken" -> "E_5/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          0,
          0,
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{7/2}",
        "frobenius_schur" -> -1,
        "id" -> "E7h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_7/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}}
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
        "mulliken" -> "E_7/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          0,
          0,
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{9/2}",
        "frobenius_schur" -> -1,
        "id" -> "E9h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_9/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            }
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 9,
            "twoM" -> {-9, 9}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_9/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {2, -2, -2, 2, 2, -2, -2, 2, 2, -2, -2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{11/2}",
        "frobenius_schur" -> -1,
        "id" -> "E11h",
        "image" -> "2D_2",
        "kernel" -> "n06",
        "label" -> "E_11/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 11,
            "twoM" -> {-11, 11}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_11/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          0,
          0,
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{13/2}",
        "frobenius_schur" -> -1,
        "id" -> "E13h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_13/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            }
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 13,
            "twoM" -> {-13, 13}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_13/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          0,
          0,
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{15/2}",
        "frobenius_schur" -> -1,
        "id" -> "E15h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_15/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 15,
            "twoM" -> {-15, 15}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_15/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          0,
          0,
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{17/2}",
        "frobenius_schur" -> -1,
        "id" -> "E17h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_17/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 17,
            "twoM" -> {-17, 17}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_17/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          0,
          0,
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{19/2}",
        "frobenius_schur" -> -1,
        "id" -> "E19h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_19/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 19,
            "twoM" -> {-19, 19}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_19/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          2,
          -2,
          (-1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11]),
          (Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11]),
          (-1 + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 4/11] + Exp[2 Pi I 7/11]),
          (Exp[2 Pi I 2/11] + Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 9/11]),
          (-1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 8/11]),
          (Exp[2 Pi I 3/11] + Exp[2 Pi I 8/11]),
          0,
          0,
          (-1 Exp[2 Pi I 9/44] + Exp[2 Pi I 13/44]),
          (Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 13/44]),
          (-1 Exp[2 Pi I 7/44] + Exp[2 Pi I 15/44]),
          (Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 15/44]),
          (-1 Exp[2 Pi I 5/44] + Exp[2 Pi I 17/44]),
          (Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 17/44]),
          (-1 Exp[2 Pi I 3/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 19/44]),
          (-2 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (2 Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{21/2}",
        "frobenius_schur" -> -1,
        "id" -> "E21h",
        "image" -> "2D_22",
        "kernel" -> "n00",
        "label" -> "E_21/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
            {
              {Exp[2 Pi I/11], 0},
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {-1 Exp[2 Pi I/11], 0},
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              },
              {0, Exp[2 Pi I/11]}
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              },
              {0, -1 Exp[2 Pi I/11]}
            },
            {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
            {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
            {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
            {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
            {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
            {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
            {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
            {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
            {
              {0, Exp[2 Pi I/44]},
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/44]},
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              }
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              },
              {Exp[2 Pi I/44], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              },
              {-1 Exp[2 Pi I/44], 0}
            },
            {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
            {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
            {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
            {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
            {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
            {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
            {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
            {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
                0
              },
              {0, -1 Exp[2 Pi I/44]}
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
                0
              },
              {0, Exp[2 Pi I/44]}
            },
            {
              {-1 Exp[2 Pi I/44], 0},
              {
                0,
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {Exp[2 Pi I/44], 0},
              {
                0,
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
            {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
            {
              {
                0,
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              },
              {-1 Exp[2 Pi I/11], 0}
            },
            {
              {
                0,
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              },
              {Exp[2 Pi I/11], 0}
            },
            {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
            {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
            {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
            {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
            {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
            {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
            {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
            {
              {0, -1 Exp[2 Pi I/11]},
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/11]},
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
                0
              }
            },
            {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
            {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}}
          },
          "construction" -> <|
            "method" -> "wigner",
            "note" -> "D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity",
            "parity" -> "+1",
            "twoJ" -> 21,
            "twoM" -> {-21, 21}
          |>,
          "dim" -> 2,
          "unitary" -> True
        |>,
        "mulliken" -> "E_21/2",
        "pair_label" -> Null,
        "spinor" -> True
      |>
    },
    "vector_irreps" -> "rotation/D11h#/character_table/irreps"
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "A1p",
      "A2p",
      "E1p",
      "E2p",
      "E3p",
      "E4p",
      "E5p",
      "A1pp",
      "A2pp",
      "E1pp",
      "E2pp",
      "E3pp",
      "E4pp",
      "E5pp",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h",
      "E19h",
      "E21h"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1p",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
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
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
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
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E1p",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E2p",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3p",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E3p",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3p",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E3p",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E4p",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E4p",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E4p",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E4p",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E4p",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E4p",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E4p",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E4p",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E4p",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E4p",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5p",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E5p",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5p",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E5p",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E5p",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E5p",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "A1pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "A1pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "A1pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "A1pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "A1pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "A1pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "A1pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "A1pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "a" -> "A1pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "a" -> "A1pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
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
        "a" -> "A2pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "A2pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "A2pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "A2pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "A2pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "A2pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "A2pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "A2pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "A2pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "a" -> "A2pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "a" -> "A2pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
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
        "a" -> "E1pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E2pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E2pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E2pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "E3pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E3pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E3pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E3pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E3pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E3pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E3pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E3pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E4pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E4pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E4pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E4pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E4pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E5pp",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E5pp",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5pp",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E5pp",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E5pp",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E5pp",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E21h",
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
        "a" -> "E5pp",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E5pp",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E5pp",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5pp",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E1h",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E1h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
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
        "a" -> "E1h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E1h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E1h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E3h",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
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
        "a" -> "E3h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E3h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E3h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E3h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
            "c" -> "E5pp",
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
        "a" -> "E5h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E5h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E5h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E5h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E7h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E7h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E7h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E7h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 2,
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E9h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E9h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 1|>}|>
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
        "a" -> "E11h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
            "c" -> "A1pp",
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
            "c" -> "A2pp",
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
        "a" -> "E11h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E11h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E11h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
        "a" -> "E13h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E13h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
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
        "a" -> "E15h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
        "a" -> "E15h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5pp",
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
        "a" -> "E15h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
            "c" -> "E5pp",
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
        "a" -> "E17h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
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
        "a" -> "E19h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
        "a" -> "E19h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E2p",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E1pp",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21h",
        "b" -> "E21h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1p",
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
            "c" -> "A2p",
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
      |>
    },
    "vector_products" -> "rotation/D11h#/clebsch_gordan/products"
  |>,
  "elements" -> <|
    "count" -> 88,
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
        "class_id" -> "C11",
        "class_label" -> "2C_11",
        "euler_sign" -> 1,
        "index" -> 2,
        "inverse" -> 4,
        "matrix" -> {{-1 Exp[2 Pi I 5/11], 0}, {0, -1 Exp[2 Pi I 6/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {1, 11},
        "symbol" -> "C_11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 1,
        "class_id" -> "bC11",
        "class_label" -> "bar 2C_11",
        "euler_sign" -> -1,
        "index" -> 3,
        "inverse" -> 5,
        "matrix" -> {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {12, 11},
        "symbol" -> "bar C_11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 2,
        "class_id" -> "C11",
        "class_label" -> "2C_11",
        "euler_sign" -> 1,
        "index" -> 4,
        "inverse" -> 2,
        "matrix" -> {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {21, 11},
        "symbol" -> "C_11^10"
      |>,
      <|
        "bar" -> 1,
        "base" -> 2,
        "class_id" -> "bC11",
        "class_label" -> "bar 2C_11",
        "euler_sign" -> -1,
        "index" -> 5,
        "inverse" -> 3,
        "matrix" -> {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {10, 11},
        "symbol" -> "bar C_11^10"
      |>,
      <|
        "bar" -> 0,
        "base" -> 3,
        "class_id" -> "C112",
        "class_label" -> "2C_11^2",
        "euler_sign" -> 1,
        "index" -> 6,
        "inverse" -> 8,
        "matrix" -> {
          {
            (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
            0
          },
          {0, Exp[2 Pi I/11]}
        },
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {2, 11},
        "symbol" -> "C_11^2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 3,
        "class_id" -> "bC112",
        "class_label" -> "bar 2C_11^2",
        "euler_sign" -> -1,
        "index" -> 7,
        "inverse" -> 9,
        "matrix" -> {
          {
            (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
            0
          },
          {0, -1 Exp[2 Pi I/11]}
        },
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {13, 11},
        "symbol" -> "bar C_11^2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 4,
        "class_id" -> "C112",
        "class_label" -> "2C_11^2",
        "euler_sign" -> 1,
        "index" -> 8,
        "inverse" -> 6,
        "matrix" -> {
          {Exp[2 Pi I/11], 0},
          {
            0,
            (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
          }
        },
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {20, 11},
        "symbol" -> "C_11^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 4,
        "class_id" -> "bC112",
        "class_label" -> "bar 2C_11^2",
        "euler_sign" -> -1,
        "index" -> 9,
        "inverse" -> 7,
        "matrix" -> {
          {-1 Exp[2 Pi I/11], 0},
          {
            0,
            (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
          }
        },
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {9, 11},
        "symbol" -> "bar C_11^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 5,
        "class_id" -> "C113",
        "class_label" -> "2C_11^3",
        "euler_sign" -> 1,
        "index" -> 10,
        "inverse" -> 12,
        "matrix" -> {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {3, 11},
        "symbol" -> "C_11^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 5,
        "class_id" -> "bC113",
        "class_label" -> "bar 2C_11^3",
        "euler_sign" -> -1,
        "index" -> 11,
        "inverse" -> 13,
        "matrix" -> {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {14, 11},
        "symbol" -> "bar C_11^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 6,
        "class_id" -> "C113",
        "class_label" -> "2C_11^3",
        "euler_sign" -> 1,
        "index" -> 12,
        "inverse" -> 10,
        "matrix" -> {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {19, 11},
        "symbol" -> "C_11^8"
      |>,
      <|
        "bar" -> 1,
        "base" -> 6,
        "class_id" -> "bC113",
        "class_label" -> "bar 2C_11^3",
        "euler_sign" -> -1,
        "index" -> 13,
        "inverse" -> 11,
        "matrix" -> {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {8, 11},
        "symbol" -> "bar C_11^8"
      |>,
      <|
        "bar" -> 0,
        "base" -> 7,
        "class_id" -> "C114",
        "class_label" -> "2C_11^4",
        "euler_sign" -> 1,
        "index" -> 14,
        "inverse" -> 16,
        "matrix" -> {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {4, 11},
        "symbol" -> "C_11^4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 7,
        "class_id" -> "bC114",
        "class_label" -> "bar 2C_11^4",
        "euler_sign" -> -1,
        "index" -> 15,
        "inverse" -> 17,
        "matrix" -> {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {15, 11},
        "symbol" -> "bar C_11^4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 8,
        "class_id" -> "C114",
        "class_label" -> "2C_11^4",
        "euler_sign" -> 1,
        "index" -> 16,
        "inverse" -> 14,
        "matrix" -> {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {18, 11},
        "symbol" -> "C_11^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 8,
        "class_id" -> "bC114",
        "class_label" -> "bar 2C_11^4",
        "euler_sign" -> -1,
        "index" -> 17,
        "inverse" -> 15,
        "matrix" -> {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {7, 11},
        "symbol" -> "bar C_11^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 9,
        "class_id" -> "C115",
        "class_label" -> "2C_11^5",
        "euler_sign" -> 1,
        "index" -> 18,
        "inverse" -> 20,
        "matrix" -> {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {5, 11},
        "symbol" -> "C_11^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 9,
        "class_id" -> "bC115",
        "class_label" -> "bar 2C_11^5",
        "euler_sign" -> -1,
        "index" -> 19,
        "inverse" -> 21,
        "matrix" -> {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {16, 11},
        "symbol" -> "bar C_11^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 10,
        "class_id" -> "C115",
        "class_label" -> "2C_11^5",
        "euler_sign" -> 1,
        "index" -> 20,
        "inverse" -> 18,
        "matrix" -> {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {17, 11},
        "symbol" -> "C_11^6"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "bC115",
        "class_label" -> "bar 2C_11^5",
        "euler_sign" -> -1,
        "index" -> 21,
        "inverse" -> 19,
        "matrix" -> {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {6, 11},
        "symbol" -> "bar C_11^6"
      |>,
      <|
        "bar" -> 0,
        "base" -> 11,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 22,
        "inverse" -> 23,
        "matrix" -> {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 11,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 23,
        "inverse" -> 22,
        "matrix" -> {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 12,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 24,
        "inverse" -> 25,
        "matrix" -> {{0, -1 Exp[2 Pi I 13/44]}, {-1 Exp[2 Pi I 9/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 25,
        "inverse" -> 24,
        "matrix" -> {{0, Exp[2 Pi I 13/44]}, {Exp[2 Pi I 9/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 26,
        "inverse" -> 27,
        "matrix" -> {{0, -1 Exp[2 Pi I 15/44]}, {-1 Exp[2 Pi I 7/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 13,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 27,
        "inverse" -> 26,
        "matrix" -> {{0, Exp[2 Pi I 15/44]}, {Exp[2 Pi I 7/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 14,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 28,
        "inverse" -> 29,
        "matrix" -> {{0, -1 Exp[2 Pi I 17/44]}, {-1 Exp[2 Pi I 5/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 14,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 29,
        "inverse" -> 28,
        "matrix" -> {{0, Exp[2 Pi I 17/44]}, {Exp[2 Pi I 5/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 15,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 30,
        "inverse" -> 31,
        "matrix" -> {{0, -1 Exp[2 Pi I 19/44]}, {-1 Exp[2 Pi I 3/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 31,
        "inverse" -> 30,
        "matrix" -> {{0, Exp[2 Pi I 19/44]}, {Exp[2 Pi I 3/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 32,
        "inverse" -> 33,
        "matrix" -> {
          {
            0,
            (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
          },
          {-1 Exp[2 Pi I/44], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 16,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 33,
        "inverse" -> 32,
        "matrix" -> {
          {
            0,
            (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
          },
          {Exp[2 Pi I/44], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 17,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 34,
        "inverse" -> 35,
        "matrix" -> {
          {0, -1 Exp[2 Pi I/44]},
          {
            (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
            0
          }
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 17,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 35,
        "inverse" -> 34,
        "matrix" -> {
          {0, Exp[2 Pi I/44]},
          {
            (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
            0
          }
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 18,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 36,
        "inverse" -> 37,
        "matrix" -> {{0, -1 Exp[2 Pi I 3/44]}, {-1 Exp[2 Pi I 19/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 37,
        "inverse" -> 36,
        "matrix" -> {{0, Exp[2 Pi I 3/44]}, {Exp[2 Pi I 19/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 38,
        "inverse" -> 39,
        "matrix" -> {{0, -1 Exp[2 Pi I 5/44]}, {-1 Exp[2 Pi I 17/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 39,
        "inverse" -> 38,
        "matrix" -> {{0, Exp[2 Pi I 5/44]}, {Exp[2 Pi I 17/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 20,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 40,
        "inverse" -> 41,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/44]}, {-1 Exp[2 Pi I 15/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 20,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 41,
        "inverse" -> 40,
        "matrix" -> {{0, Exp[2 Pi I 7/44]}, {Exp[2 Pi I 15/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 21,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> -1,
        "index" -> 42,
        "inverse" -> 43,
        "matrix" -> {{0, -1 Exp[2 Pi I 9/44]}, {-1 Exp[2 Pi I 13/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 21,
        "class_id" -> "C2",
        "class_label" -> "22C_2",
        "euler_sign" -> 1,
        "index" -> 43,
        "inverse" -> 42,
        "matrix" -> {{0, Exp[2 Pi I 9/44]}, {Exp[2 Pi I 13/44], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 22,
        "class_id" -> "sh",
        "class_label" -> "2sigma_h",
        "euler_sign" -> 1,
        "index" -> 44,
        "inverse" -> 45,
        "matrix" -> {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_h"
      |>,
      <|
        "bar" -> 1,
        "base" -> 22,
        "class_id" -> "sh",
        "class_label" -> "2sigma_h",
        "euler_sign" -> -1,
        "index" -> 45,
        "inverse" -> 44,
        "matrix" -> {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_h"
      |>,
      <|
        "bar" -> 0,
        "base" -> 23,
        "class_id" -> "S11",
        "class_label" -> "2S_11",
        "euler_sign" -> 1,
        "index" -> 46,
        "inverse" -> 48,
        "matrix" -> {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {35, 22},
        "symbol" -> "S_11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 23,
        "class_id" -> "bS11",
        "class_label" -> "bar 2S_11",
        "euler_sign" -> -1,
        "index" -> 47,
        "inverse" -> 49,
        "matrix" -> {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {13, 22},
        "symbol" -> "bar S_11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 24,
        "class_id" -> "S11",
        "class_label" -> "2S_11",
        "euler_sign" -> 1,
        "index" -> 48,
        "inverse" -> 46,
        "matrix" -> {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {9, 22},
        "symbol" -> "S_11^21"
      |>,
      <|
        "bar" -> 1,
        "base" -> 24,
        "class_id" -> "bS11",
        "class_label" -> "bar 2S_11",
        "euler_sign" -> -1,
        "index" -> 49,
        "inverse" -> 47,
        "matrix" -> {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {31, 22},
        "symbol" -> "bar S_11^21"
      |>,
      <|
        "bar" -> 0,
        "base" -> 25,
        "class_id" -> "S119",
        "class_label" -> "2S_11^9",
        "euler_sign" -> 1,
        "index" -> 50,
        "inverse" -> 52,
        "matrix" -> {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {37, 22},
        "symbol" -> "S_11^13"
      |>,
      <|
        "bar" -> 1,
        "base" -> 25,
        "class_id" -> "bS119",
        "class_label" -> "bar 2S_11^9",
        "euler_sign" -> -1,
        "index" -> 51,
        "inverse" -> 53,
        "matrix" -> {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {15, 22},
        "symbol" -> "bar S_11^13"
      |>,
      <|
        "bar" -> 0,
        "base" -> 26,
        "class_id" -> "S119",
        "class_label" -> "2S_11^9",
        "euler_sign" -> 1,
        "index" -> 52,
        "inverse" -> 50,
        "matrix" -> {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {7, 22},
        "symbol" -> "S_11^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 26,
        "class_id" -> "bS119",
        "class_label" -> "bar 2S_11^9",
        "euler_sign" -> -1,
        "index" -> 53,
        "inverse" -> 51,
        "matrix" -> {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {29, 22},
        "symbol" -> "bar S_11^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 27,
        "class_id" -> "S113",
        "class_label" -> "2S_11^3",
        "euler_sign" -> 1,
        "index" -> 54,
        "inverse" -> 56,
        "matrix" -> {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {39, 22},
        "symbol" -> "S_11^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 27,
        "class_id" -> "bS113",
        "class_label" -> "bar 2S_11^3",
        "euler_sign" -> -1,
        "index" -> 55,
        "inverse" -> 57,
        "matrix" -> {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {17, 22},
        "symbol" -> "bar S_11^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 28,
        "class_id" -> "S113",
        "class_label" -> "2S_11^3",
        "euler_sign" -> 1,
        "index" -> 56,
        "inverse" -> 54,
        "matrix" -> {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {5, 22},
        "symbol" -> "S_11^19"
      |>,
      <|
        "bar" -> 1,
        "base" -> 28,
        "class_id" -> "bS113",
        "class_label" -> "bar 2S_11^3",
        "euler_sign" -> -1,
        "index" -> 57,
        "inverse" -> 55,
        "matrix" -> {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {27, 22},
        "symbol" -> "bar S_11^19"
      |>,
      <|
        "bar" -> 0,
        "base" -> 29,
        "class_id" -> "S117",
        "class_label" -> "2S_11^7",
        "euler_sign" -> 1,
        "index" -> 58,
        "inverse" -> 60,
        "matrix" -> {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {41, 22},
        "symbol" -> "S_11^15"
      |>,
      <|
        "bar" -> 1,
        "base" -> 29,
        "class_id" -> "bS117",
        "class_label" -> "bar 2S_11^7",
        "euler_sign" -> -1,
        "index" -> 59,
        "inverse" -> 61,
        "matrix" -> {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {19, 22},
        "symbol" -> "bar S_11^15"
      |>,
      <|
        "bar" -> 0,
        "base" -> 30,
        "class_id" -> "S117",
        "class_label" -> "2S_11^7",
        "euler_sign" -> 1,
        "index" -> 60,
        "inverse" -> 58,
        "matrix" -> {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {3, 22},
        "symbol" -> "S_11^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 30,
        "class_id" -> "bS117",
        "class_label" -> "bar 2S_11^7",
        "euler_sign" -> -1,
        "index" -> 61,
        "inverse" -> 59,
        "matrix" -> {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {25, 22},
        "symbol" -> "bar S_11^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 31,
        "class_id" -> "S115",
        "class_label" -> "2S_11^5",
        "euler_sign" -> 1,
        "index" -> 62,
        "inverse" -> 64,
        "matrix" -> {
          {Exp[2 Pi I/44], 0},
          {
            0,
            (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
          }
        },
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {43, 22},
        "symbol" -> "S_11^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 31,
        "class_id" -> "bS115",
        "class_label" -> "bar 2S_11^5",
        "euler_sign" -> -1,
        "index" -> 63,
        "inverse" -> 65,
        "matrix" -> {
          {-1 Exp[2 Pi I/44], 0},
          {
            0,
            (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
          }
        },
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {21, 22},
        "symbol" -> "bar S_11^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 32,
        "class_id" -> "S115",
        "class_label" -> "2S_11^5",
        "euler_sign" -> 1,
        "index" -> 64,
        "inverse" -> 62,
        "matrix" -> {
          {
            (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
            0
          },
          {0, Exp[2 Pi I/44]}
        },
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {1, 22},
        "symbol" -> "S_11^17"
      |>,
      <|
        "bar" -> 1,
        "base" -> 32,
        "class_id" -> "bS115",
        "class_label" -> "bar 2S_11^5",
        "euler_sign" -> -1,
        "index" -> 65,
        "inverse" -> 63,
        "matrix" -> {
          {
            (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
            0
          },
          {0, -1 Exp[2 Pi I/44]}
        },
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {23, 22},
        "symbol" -> "bar S_11^17"
      |>,
      <|
        "bar" -> 0,
        "base" -> 33,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 66,
        "inverse" -> 67,
        "matrix" -> {{0, 1}, {-1, 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 33,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 67,
        "inverse" -> 66,
        "matrix" -> {{0, -1}, {1, 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 34,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 68,
        "inverse" -> 69,
        "matrix" -> {{0, Exp[2 Pi I 6/11]}, {-1 Exp[2 Pi I 5/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 34,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 69,
        "inverse" -> 68,
        "matrix" -> {{0, -1 Exp[2 Pi I 6/11]}, {Exp[2 Pi I 5/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 35,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 70,
        "inverse" -> 71,
        "matrix" -> {
          {0, -1 Exp[2 Pi I/11]},
          {
            (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 35,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 71,
        "inverse" -> 70,
        "matrix" -> {
          {0, Exp[2 Pi I/11]},
          {
            (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 36,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 72,
        "inverse" -> 73,
        "matrix" -> {{0, Exp[2 Pi I 7/11]}, {-1 Exp[2 Pi I 4/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 36,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 73,
        "inverse" -> 72,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/11]}, {Exp[2 Pi I 4/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 37,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 74,
        "inverse" -> 75,
        "matrix" -> {{0, -1 Exp[2 Pi I 2/11]}, {Exp[2 Pi I 9/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 37,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 75,
        "inverse" -> 74,
        "matrix" -> {{0, Exp[2 Pi I 2/11]}, {-1 Exp[2 Pi I 9/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 38,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 76,
        "inverse" -> 77,
        "matrix" -> {{0, Exp[2 Pi I 8/11]}, {-1 Exp[2 Pi I 3/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 38,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 77,
        "inverse" -> 76,
        "matrix" -> {{0, -1 Exp[2 Pi I 8/11]}, {Exp[2 Pi I 3/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 39,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 78,
        "inverse" -> 79,
        "matrix" -> {{0, -1 Exp[2 Pi I 3/11]}, {Exp[2 Pi I 8/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 39,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 79,
        "inverse" -> 78,
        "matrix" -> {{0, Exp[2 Pi I 3/11]}, {-1 Exp[2 Pi I 8/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 40,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 80,
        "inverse" -> 81,
        "matrix" -> {{0, Exp[2 Pi I 9/11]}, {-1 Exp[2 Pi I 2/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 40,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 81,
        "inverse" -> 80,
        "matrix" -> {{0, -1 Exp[2 Pi I 9/11]}, {Exp[2 Pi I 2/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 41,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 82,
        "inverse" -> 83,
        "matrix" -> {{0, -1 Exp[2 Pi I 4/11]}, {Exp[2 Pi I 7/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 41,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 83,
        "inverse" -> 82,
        "matrix" -> {{0, Exp[2 Pi I 4/11]}, {-1 Exp[2 Pi I 7/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 42,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 84,
        "inverse" -> 85,
        "matrix" -> {
          {
            0,
            (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
          },
          {-1 Exp[2 Pi I/11], 0}
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 42,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 85,
        "inverse" -> 84,
        "matrix" -> {
          {
            0,
            (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
          },
          {Exp[2 Pi I/11], 0}
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 43,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> 1,
        "index" -> 86,
        "inverse" -> 87,
        "matrix" -> {{0, -1 Exp[2 Pi I 5/11]}, {Exp[2 Pi I 6/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 43,
        "class_id" -> "sv",
        "class_label" -> "22sigma_v",
        "euler_sign" -> -1,
        "index" -> 87,
        "inverse" -> 86,
        "matrix" -> {{0, Exp[2 Pi I 5/11]}, {-1 Exp[2 Pi I 6/11], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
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
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87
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
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86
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
        18,
        19,
        12,
        13,
        21,
        20,
        16,
        17,
        42,
        43,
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
        33,
        32,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        47,
        46,
        50,
        51,
        44,
        45,
        54,
        55,
        48,
        49,
        58,
        59,
        52,
        53,
        62,
        63,
        56,
        57,
        64,
        65,
        60,
        61,
        86,
        87,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85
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
        19,
        18,
        13,
        12,
        20,
        21,
        17,
        16,
        43,
        42,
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
        32,
        33,
        35,
        34,
        37,
        36,
        39,
        38,
        41,
        40,
        46,
        47,
        51,
        50,
        45,
        44,
        55,
        54,
        49,
        48,
        59,
        58,
        53,
        52,
        63,
        62,
        57,
        56,
        65,
        64,
        61,
        60,
        87,
        86,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84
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
        20,
        21,
        14,
        15,
        19,
        18,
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
        22,
        23,
        48,
        49,
        45,
        44,
        52,
        53,
        46,
        47,
        56,
        57,
        50,
        51,
        60,
        61,
        54,
        55,
        64,
        65,
        58,
        59,
        62,
        63,
        69,
        68,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67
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
        21,
        20,
        15,
        14,
        18,
        19,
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
        34,
        35,
        37,
        36,
        39,
        38,
        41,
        40,
        43,
        42,
        23,
        22,
        49,
        48,
        44,
        45,
        53,
        52,
        47,
        46,
        57,
        56,
        51,
        50,
        61,
        60,
        55,
        54,
        65,
        64,
        59,
        58,
        63,
        62,
        68,
        69,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66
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
        18,
        19,
        4,
        5,
        21,
        20,
        8,
        9,
        17,
        16,
        12,
        13,
        40,
        41,
        42,
        43,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        31,
        30,
        33,
        32,
        34,
        35,
        36,
        37,
        38,
        39,
        51,
        50,
        54,
        55,
        47,
        46,
        58,
        59,
        44,
        45,
        62,
        63,
        48,
        49,
        64,
        65,
        52,
        53,
        60,
        61,
        56,
        57,
        84,
        85,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83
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
        19,
        18,
        5,
        4,
        20,
        21,
        9,
        8,
        16,
        17,
        13,
        12,
        41,
        40,
        43,
        42,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        30,
        31,
        32,
        33,
        35,
        34,
        37,
        36,
        39,
        38,
        50,
        51,
        55,
        54,
        46,
        47,
        59,
        58,
        45,
        44,
        63,
        62,
        49,
        48,
        65,
        64,
        53,
        52,
        61,
        60,
        57,
        56,
        85,
        84,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82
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
        20,
        21,
        6,
        7,
        19,
        18,
        10,
        11,
        15,
        14,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        35,
        34,
        37,
        36,
        38,
        39,
        40,
        41,
        42,
        43,
        22,
        23,
        24,
        25,
        52,
        53,
        49,
        48,
        56,
        57,
        45,
        44,
        60,
        61,
        46,
        47,
        64,
        65,
        50,
        51,
        62,
        63,
        54,
        55,
        58,
        59,
        71,
        70,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68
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
        21,
        20,
        7,
        6,
        18,
        19,
        11,
        10,
        14,
        15,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        34,
        35,
        36,
        37,
        39,
        38,
        41,
        40,
        43,
        42,
        23,
        22,
        25,
        24,
        53,
        52,
        48,
        49,
        57,
        56,
        44,
        45,
        61,
        60,
        47,
        46,
        65,
        64,
        51,
        50,
        63,
        62,
        55,
        54,
        59,
        58,
        70,
        71,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69
      },
      {
        10,
        11,
        14,
        15,
        6,
        7,
        18,
        19,
        2,
        3,
        21,
        20,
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
        38,
        39,
        40,
        41,
        42,
        43,
        22,
        23,
        24,
        25,
        26,
        27,
        29,
        28,
        31,
        30,
        33,
        32,
        34,
        35,
        36,
        37,
        55,
        54,
        58,
        59,
        51,
        50,
        62,
        63,
        47,
        46,
        64,
        65,
        44,
        45,
        60,
        61,
        48,
        49,
        56,
        57,
        52,
        53,
        82,
        83,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81
      },
      {
        11,
        10,
        15,
        14,
        7,
        6,
        19,
        18,
        3,
        2,
        20,
        21,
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
        39,
        38,
        41,
        40,
        43,
        42,
        23,
        22,
        25,
        24,
        27,
        26,
        28,
        29,
        30,
        31,
        32,
        33,
        35,
        34,
        37,
        36,
        54,
        55,
        59,
        58,
        50,
        51,
        63,
        62,
        46,
        47,
        65,
        64,
        45,
        44,
        61,
        60,
        49,
        48,
        57,
        56,
        53,
        52,
        83,
        82,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80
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
        20,
        21,
        0,
        1,
        19,
        18,
        2,
        3,
        15,
        14,
        6,
        7,
        11,
        10,
        28,
        29,
        30,
        31,
        32,
        33,
        35,
        34,
        37,
        36,
        39,
        38,
        40,
        41,
        42,
        43,
        22,
        23,
        24,
        25,
        26,
        27,
        56,
        57,
        53,
        52,
        60,
        61,
        49,
        48,
        64,
        65,
        45,
        44,
        62,
        63,
        46,
        47,
        58,
        59,
        50,
        51,
        54,
        55,
        73,
        72,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70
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
        21,
        20,
        1,
        0,
        18,
        19,
        3,
        2,
        14,
        15,
        7,
        6,
        10,
        11,
        29,
        28,
        31,
        30,
        33,
        32,
        34,
        35,
        36,
        37,
        38,
        39,
        41,
        40,
        43,
        42,
        23,
        22,
        25,
        24,
        27,
        26,
        57,
        56,
        52,
        53,
        61,
        60,
        48,
        49,
        65,
        64,
        44,
        45,
        63,
        62,
        47,
        46,
        59,
        58,
        51,
        50,
        55,
        54,
        72,
        73,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71
      },
      {
        14,
        15,
        18,
        19,
        10,
        11,
        21,
        20,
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
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        22,
        23,
        24,
        25,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
        34,
        35,
        59,
        58,
        62,
        63,
        55,
        54,
        64,
        65,
        51,
        50,
        60,
        61,
        47,
        46,
        56,
        57,
        44,
        45,
        52,
        53,
        48,
        49,
        80,
        81,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79
      },
      {
        15,
        14,
        19,
        18,
        11,
        10,
        20,
        21,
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
        37,
        36,
        39,
        38,
        41,
        40,
        43,
        42,
        23,
        22,
        25,
        24,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        35,
        34,
        58,
        59,
        63,
        62,
        54,
        55,
        65,
        64,
        50,
        51,
        61,
        60,
        46,
        47,
        57,
        56,
        45,
        44,
        53,
        52,
        49,
        48,
        81,
        80,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78
      },
      {
        16,
        17,
        12,
        13,
        20,
        21,
        8,
        9,
        19,
        18,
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
        30,
        31,
        32,
        33,
        35,
        34,
        37,
        36,
        39,
        38,
        41,
        40,
        42,
        43,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        60,
        61,
        57,
        56,
        64,
        65,
        53,
        52,
        62,
        63,
        49,
        48,
        58,
        59,
        45,
        44,
        54,
        55,
        46,
        47,
        50,
        51,
        75,
        74,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72
      },
      {
        17,
        16,
        13,
        12,
        21,
        20,
        9,
        8,
        18,
        19,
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
        31,
        30,
        33,
        32,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        43,
        42,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        61,
        60,
        56,
        57,
        65,
        64,
        52,
        53,
        63,
        62,
        48,
        49,
        59,
        58,
        44,
        45,
        55,
        54,
        47,
        46,
        51,
        50,
        74,
        75,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73
      },
      {
        18,
        19,
        21,
        20,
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
        22,
        23,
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
        63,
        62,
        64,
        65,
        59,
        58,
        60,
        61,
        55,
        54,
        56,
        57,
        51,
        50,
        52,
        53,
        47,
        46,
        48,
        49,
        44,
        45,
        78,
        79,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77
      },
      {
        19,
        18,
        20,
        21,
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
        23,
        22,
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
        62,
        63,
        65,
        64,
        58,
        59,
        61,
        60,
        54,
        55,
        57,
        56,
        50,
        51,
        53,
        52,
        46,
        47,
        49,
        48,
        45,
        44,
        79,
        78,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76
      },
      {
        20,
        21,
        16,
        17,
        19,
        18,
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
        32,
        33,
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
        64,
        65,
        61,
        60,
        62,
        63,
        57,
        56,
        58,
        59,
        53,
        52,
        54,
        55,
        49,
        48,
        50,
        51,
        45,
        44,
        46,
        47,
        77,
        76,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74
      },
      {
        21,
        20,
        17,
        16,
        18,
        19,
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
        33,
        32,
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
        65,
        64,
        60,
        61,
        63,
        62,
        56,
        57,
        59,
        58,
        52,
        53,
        55,
        54,
        48,
        49,
        51,
        50,
        44,
        45,
        47,
        46,
        76,
        77,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75
      },
      {
        22,
        23,
        24,
        25,
        42,
        43,
        26,
        27,
        40,
        41,
        28,
        29,
        38,
        39,
        30,
        31,
        36,
        37,
        32,
        33,
        34,
        35,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        66,
        67,
        68,
        69,
        86,
        87,
        70,
        71,
        84,
        85,
        72,
        73,
        82,
        83,
        74,
        75,
        80,
        81,
        76,
        77,
        78,
        79,
        45,
        44,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48
      },
      {
        23,
        22,
        25,
        24,
        43,
        42,
        27,
        26,
        41,
        40,
        29,
        28,
        39,
        38,
        31,
        30,
        37,
        36,
        33,
        32,
        35,
        34,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        67,
        66,
        69,
        68,
        87,
        86,
        71,
        70,
        85,
        84,
        73,
        72,
        83,
        82,
        75,
        74,
        81,
        80,
        77,
        76,
        79,
        78,
        44,
        45,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49
      },
      {
        24,
        25,
        26,
        27,
        22,
        23,
        28,
        29,
        42,
        43,
        30,
        31,
        40,
        41,
        32,
        33,
        38,
        39,
        35,
        34,
        36,
        37,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        69,
        68,
        70,
        71,
        66,
        67,
        72,
        73,
        86,
        87,
        74,
        75,
        84,
        85,
        76,
        77,
        82,
        83,
        78,
        79,
        80,
        81,
        49,
        48,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52
      },
      {
        25,
        24,
        27,
        26,
        23,
        22,
        29,
        28,
        43,
        42,
        31,
        30,
        41,
        40,
        33,
        32,
        39,
        38,
        34,
        35,
        37,
        36,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        68,
        69,
        71,
        70,
        67,
        66,
        73,
        72,
        87,
        86,
        75,
        74,
        85,
        84,
        77,
        76,
        83,
        82,
        79,
        78,
        81,
        80,
        48,
        49,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53
      },
      {
        26,
        27,
        28,
        29,
        24,
        25,
        30,
        31,
        22,
        23,
        32,
        33,
        42,
        43,
        35,
        34,
        40,
        41,
        37,
        36,
        38,
        39,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        71,
        70,
        72,
        73,
        69,
        68,
        74,
        75,
        66,
        67,
        76,
        77,
        86,
        87,
        78,
        79,
        84,
        85,
        80,
        81,
        82,
        83,
        53,
        52,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56
      },
      {
        27,
        26,
        29,
        28,
        25,
        24,
        31,
        30,
        23,
        22,
        33,
        32,
        43,
        42,
        34,
        35,
        41,
        40,
        36,
        37,
        39,
        38,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        70,
        71,
        73,
        72,
        68,
        69,
        75,
        74,
        67,
        66,
        77,
        76,
        87,
        86,
        79,
        78,
        85,
        84,
        81,
        80,
        83,
        82,
        52,
        53,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57
      },
      {
        28,
        29,
        30,
        31,
        26,
        27,
        32,
        33,
        24,
        25,
        35,
        34,
        22,
        23,
        37,
        36,
        42,
        43,
        39,
        38,
        40,
        41,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        73,
        72,
        74,
        75,
        71,
        70,
        76,
        77,
        69,
        68,
        78,
        79,
        66,
        67,
        80,
        81,
        86,
        87,
        82,
        83,
        84,
        85,
        57,
        56,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60
      },
      {
        29,
        28,
        31,
        30,
        27,
        26,
        33,
        32,
        25,
        24,
        34,
        35,
        23,
        22,
        36,
        37,
        43,
        42,
        38,
        39,
        41,
        40,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        72,
        73,
        75,
        74,
        70,
        71,
        77,
        76,
        68,
        69,
        79,
        78,
        67,
        66,
        81,
        80,
        87,
        86,
        83,
        82,
        85,
        84,
        56,
        57,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61
      },
      {
        30,
        31,
        32,
        33,
        28,
        29,
        35,
        34,
        26,
        27,
        37,
        36,
        24,
        25,
        39,
        38,
        22,
        23,
        41,
        40,
        42,
        43,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        75,
        74,
        76,
        77,
        73,
        72,
        78,
        79,
        71,
        70,
        80,
        81,
        69,
        68,
        82,
        83,
        66,
        67,
        84,
        85,
        86,
        87,
        61,
        60,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64
      },
      {
        31,
        30,
        33,
        32,
        29,
        28,
        34,
        35,
        27,
        26,
        36,
        37,
        25,
        24,
        38,
        39,
        23,
        22,
        40,
        41,
        43,
        42,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        74,
        75,
        77,
        76,
        72,
        73,
        79,
        78,
        70,
        71,
        81,
        80,
        68,
        69,
        83,
        82,
        67,
        66,
        85,
        84,
        87,
        86,
        60,
        61,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65
      },
      {
        32,
        33,
        35,
        34,
        30,
        31,
        37,
        36,
        28,
        29,
        39,
        38,
        26,
        27,
        41,
        40,
        24,
        25,
        43,
        42,
        22,
        23,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        77,
        76,
        78,
        79,
        75,
        74,
        80,
        81,
        73,
        72,
        82,
        83,
        71,
        70,
        84,
        85,
        69,
        68,
        86,
        87,
        66,
        67,
        65,
        64,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62
      },
      {
        33,
        32,
        34,
        35,
        31,
        30,
        36,
        37,
        29,
        28,
        38,
        39,
        27,
        26,
        40,
        41,
        25,
        24,
        42,
        43,
        23,
        22,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        76,
        77,
        79,
        78,
        74,
        75,
        81,
        80,
        72,
        73,
        83,
        82,
        70,
        71,
        85,
        84,
        68,
        69,
        87,
        86,
        67,
        66,
        64,
        65,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63
      },
      {
        34,
        35,
        36,
        37,
        33,
        32,
        38,
        39,
        31,
        30,
        40,
        41,
        29,
        28,
        42,
        43,
        27,
        26,
        22,
        23,
        25,
        24,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        78,
        79,
        81,
        80,
        76,
        77,
        83,
        82,
        74,
        75,
        85,
        84,
        72,
        73,
        87,
        86,
        70,
        71,
        67,
        66,
        68,
        69,
        62,
        63,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59
      },
      {
        35,
        34,
        37,
        36,
        32,
        33,
        39,
        38,
        30,
        31,
        41,
        40,
        28,
        29,
        43,
        42,
        26,
        27,
        23,
        22,
        24,
        25,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        79,
        78,
        80,
        81,
        77,
        76,
        82,
        83,
        75,
        74,
        84,
        85,
        73,
        72,
        86,
        87,
        71,
        70,
        66,
        67,
        69,
        68,
        63,
        62,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58
      },
      {
        36,
        37,
        38,
        39,
        34,
        35,
        40,
        41,
        33,
        32,
        42,
        43,
        31,
        30,
        22,
        23,
        29,
        28,
        24,
        25,
        27,
        26,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        80,
        81,
        83,
        82,
        78,
        79,
        85,
        84,
        76,
        77,
        87,
        86,
        74,
        75,
        67,
        66,
        72,
        73,
        68,
        69,
        70,
        71,
        58,
        59,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55
      },
      {
        37,
        36,
        39,
        38,
        35,
        34,
        41,
        40,
        32,
        33,
        43,
        42,
        30,
        31,
        23,
        22,
        28,
        29,
        25,
        24,
        26,
        27,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        81,
        80,
        82,
        83,
        79,
        78,
        84,
        85,
        77,
        76,
        86,
        87,
        75,
        74,
        66,
        67,
        73,
        72,
        69,
        68,
        71,
        70,
        59,
        58,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54
      },
      {
        38,
        39,
        40,
        41,
        36,
        37,
        42,
        43,
        34,
        35,
        22,
        23,
        33,
        32,
        24,
        25,
        31,
        30,
        26,
        27,
        29,
        28,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        82,
        83,
        85,
        84,
        80,
        81,
        87,
        86,
        78,
        79,
        67,
        66,
        76,
        77,
        68,
        69,
        74,
        75,
        70,
        71,
        72,
        73,
        54,
        55,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51
      },
      {
        39,
        38,
        41,
        40,
        37,
        36,
        43,
        42,
        35,
        34,
        23,
        22,
        32,
        33,
        25,
        24,
        30,
        31,
        27,
        26,
        28,
        29,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        83,
        82,
        84,
        85,
        81,
        80,
        86,
        87,
        79,
        78,
        66,
        67,
        77,
        76,
        69,
        68,
        75,
        74,
        71,
        70,
        73,
        72,
        55,
        54,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50
      },
      {
        40,
        41,
        42,
        43,
        38,
        39,
        22,
        23,
        36,
        37,
        24,
        25,
        34,
        35,
        26,
        27,
        33,
        32,
        28,
        29,
        31,
        30,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        84,
        85,
        87,
        86,
        82,
        83,
        67,
        66,
        80,
        81,
        68,
        69,
        78,
        79,
        70,
        71,
        76,
        77,
        72,
        73,
        74,
        75,
        50,
        51,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47
      },
      {
        41,
        40,
        43,
        42,
        39,
        38,
        23,
        22,
        37,
        36,
        25,
        24,
        35,
        34,
        27,
        26,
        32,
        33,
        29,
        28,
        30,
        31,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        85,
        84,
        86,
        87,
        83,
        82,
        66,
        67,
        81,
        80,
        69,
        68,
        79,
        78,
        71,
        70,
        77,
        76,
        73,
        72,
        75,
        74,
        51,
        50,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46
      },
      {
        42,
        43,
        22,
        23,
        40,
        41,
        24,
        25,
        38,
        39,
        26,
        27,
        36,
        37,
        28,
        29,
        34,
        35,
        30,
        31,
        33,
        32,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        86,
        87,
        67,
        66,
        84,
        85,
        68,
        69,
        82,
        83,
        70,
        71,
        80,
        81,
        72,
        73,
        78,
        79,
        74,
        75,
        76,
        77,
        46,
        47,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44
      },
      {
        43,
        42,
        23,
        22,
        41,
        40,
        25,
        24,
        39,
        38,
        27,
        26,
        37,
        36,
        29,
        28,
        35,
        34,
        31,
        30,
        32,
        33,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        87,
        86,
        66,
        67,
        85,
        84,
        69,
        68,
        83,
        82,
        71,
        70,
        81,
        80,
        73,
        72,
        79,
        78,
        75,
        74,
        77,
        76,
        47,
        46,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45
      },
      {
        44,
        45,
        47,
        46,
        48,
        49,
        51,
        50,
        52,
        53,
        55,
        54,
        56,
        57,
        59,
        58,
        60,
        61,
        63,
        62,
        64,
        65,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        1,
        0,
        2,
        3,
        5,
        4,
        6,
        7,
        9,
        8,
        10,
        11,
        13,
        12,
        14,
        15,
        17,
        16,
        18,
        19,
        21,
        20,
        22,
        23,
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
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43
      },
      {
        45,
        44,
        46,
        47,
        49,
        48,
        50,
        51,
        53,
        52,
        54,
        55,
        57,
        56,
        58,
        59,
        61,
        60,
        62,
        63,
        65,
        64,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        0,
        1,
        3,
        2,
        4,
        5,
        7,
        6,
        8,
        9,
        11,
        10,
        12,
        13,
        15,
        14,
        16,
        17,
        19,
        18,
        20,
        21,
        23,
        22,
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
        35,
        34,
        37,
        36,
        39,
        38,
        41,
        40,
        43,
        42
      },
      {
        46,
        47,
        50,
        51,
        45,
        44,
        54,
        55,
        49,
        48,
        58,
        59,
        53,
        52,
        62,
        63,
        57,
        56,
        64,
        65,
        61,
        60,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        2,
        3,
        7,
        6,
        0,
        1,
        11,
        10,
        4,
        5,
        15,
        14,
        8,
        9,
        19,
        18,
        12,
        13,
        20,
        21,
        16,
        17,
        43,
        42,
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
        35,
        34,
        37,
        36,
        39,
        38,
        41,
        40
      },
      {
        47,
        46,
        51,
        50,
        44,
        45,
        55,
        54,
        48,
        49,
        59,
        58,
        52,
        53,
        63,
        62,
        56,
        57,
        65,
        64,
        60,
        61,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        3,
        2,
        6,
        7,
        1,
        0,
        10,
        11,
        5,
        4,
        14,
        15,
        9,
        8,
        18,
        19,
        13,
        12,
        21,
        20,
        17,
        16,
        42,
        43,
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
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41
      },
      {
        48,
        49,
        44,
        45,
        52,
        53,
        47,
        46,
        56,
        57,
        51,
        50,
        60,
        61,
        55,
        54,
        64,
        65,
        59,
        58,
        62,
        63,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        5,
        4,
        0,
        1,
        9,
        8,
        2,
        3,
        13,
        12,
        6,
        7,
        17,
        16,
        10,
        11,
        21,
        20,
        14,
        15,
        18,
        19,
        24,
        25,
        27,
        26,
        29,
        28,
        31,
        30,
        33,
        32,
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
        46,
        47,
        57,
        56,
        50,
        51,
        61,
        60,
        54,
        55,
        65,
        64,
        58,
        59,
        63,
        62,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        4,
        5,
        1,
        0,
        8,
        9,
        3,
        2,
        12,
        13,
        7,
        6,
        16,
        17,
        11,
        10,
        20,
        21,
        15,
        14,
        19,
        18,
        25,
        24,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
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
        23,
        22
      },
      {
        50,
        51,
        54,
        55,
        46,
        47,
        58,
        59,
        45,
        44,
        62,
        63,
        49,
        48,
        64,
        65,
        53,
        52,
        60,
        61,
        57,
        56,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        6,
        7,
        11,
        10,
        2,
        3,
        15,
        14,
        0,
        1,
        19,
        18,
        4,
        5,
        20,
        21,
        8,
        9,
        16,
        17,
        12,
        13,
        41,
        40,
        42,
        43,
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
        35,
        34,
        37,
        36,
        39,
        38
      },
      {
        51,
        50,
        55,
        54,
        47,
        46,
        59,
        58,
        44,
        45,
        63,
        62,
        48,
        49,
        65,
        64,
        52,
        53,
        61,
        60,
        56,
        57,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        7,
        6,
        10,
        11,
        3,
        2,
        14,
        15,
        1,
        0,
        18,
        19,
        5,
        4,
        21,
        20,
        9,
        8,
        17,
        16,
        13,
        12,
        40,
        41,
        43,
        42,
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
        34,
        35,
        36,
        37,
        38,
        39
      },
      {
        52,
        53,
        48,
        49,
        56,
        57,
        44,
        45,
        60,
        61,
        47,
        46,
        64,
        65,
        51,
        50,
        62,
        63,
        55,
        54,
        58,
        59,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        9,
        8,
        4,
        5,
        13,
        12,
        0,
        1,
        17,
        16,
        2,
        3,
        21,
        20,
        6,
        7,
        18,
        19,
        10,
        11,
        14,
        15,
        26,
        27,
        29,
        28,
        31,
        30,
        33,
        32,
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
        22,
        23,
        24,
        25
      },
      {
        53,
        52,
        49,
        48,
        57,
        56,
        45,
        44,
        61,
        60,
        46,
        47,
        65,
        64,
        50,
        51,
        63,
        62,
        54,
        55,
        59,
        58,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        8,
        9,
        5,
        4,
        12,
        13,
        1,
        0,
        16,
        17,
        3,
        2,
        20,
        21,
        7,
        6,
        19,
        18,
        11,
        10,
        15,
        14,
        27,
        26,
        28,
        29,
        30,
        31,
        32,
        33,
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
        23,
        22,
        25,
        24
      },
      {
        54,
        55,
        58,
        59,
        50,
        51,
        62,
        63,
        46,
        47,
        64,
        65,
        45,
        44,
        60,
        61,
        49,
        48,
        56,
        57,
        53,
        52,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        10,
        11,
        15,
        14,
        6,
        7,
        19,
        18,
        2,
        3,
        20,
        21,
        0,
        1,
        16,
        17,
        4,
        5,
        12,
        13,
        8,
        9,
        39,
        38,
        40,
        41,
        42,
        43,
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
        35,
        34,
        37,
        36
      },
      {
        55,
        54,
        59,
        58,
        51,
        50,
        63,
        62,
        47,
        46,
        65,
        64,
        44,
        45,
        61,
        60,
        48,
        49,
        57,
        56,
        52,
        53,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        11,
        10,
        14,
        15,
        7,
        6,
        18,
        19,
        3,
        2,
        21,
        20,
        1,
        0,
        17,
        16,
        5,
        4,
        13,
        12,
        9,
        8,
        38,
        39,
        41,
        40,
        43,
        42,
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
        34,
        35,
        36,
        37
      },
      {
        56,
        57,
        52,
        53,
        60,
        61,
        48,
        49,
        64,
        65,
        44,
        45,
        62,
        63,
        47,
        46,
        58,
        59,
        51,
        50,
        54,
        55,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        13,
        12,
        8,
        9,
        17,
        16,
        4,
        5,
        21,
        20,
        0,
        1,
        18,
        19,
        2,
        3,
        14,
        15,
        6,
        7,
        10,
        11,
        28,
        29,
        31,
        30,
        33,
        32,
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
        22,
        23,
        24,
        25,
        26,
        27
      },
      {
        57,
        56,
        53,
        52,
        61,
        60,
        49,
        48,
        65,
        64,
        45,
        44,
        63,
        62,
        46,
        47,
        59,
        58,
        50,
        51,
        55,
        54,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        12,
        13,
        9,
        8,
        16,
        17,
        5,
        4,
        20,
        21,
        1,
        0,
        19,
        18,
        3,
        2,
        15,
        14,
        7,
        6,
        11,
        10,
        29,
        28,
        30,
        31,
        32,
        33,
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
        23,
        22,
        25,
        24,
        27,
        26
      },
      {
        58,
        59,
        62,
        63,
        54,
        55,
        64,
        65,
        50,
        51,
        60,
        61,
        46,
        47,
        56,
        57,
        45,
        44,
        52,
        53,
        49,
        48,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        69,
        68,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        14,
        15,
        19,
        18,
        10,
        11,
        20,
        21,
        6,
        7,
        16,
        17,
        2,
        3,
        12,
        13,
        0,
        1,
        8,
        9,
        4,
        5,
        37,
        36,
        38,
        39,
        40,
        41,
        42,
        43,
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
        35,
        34
      },
      {
        59,
        58,
        63,
        62,
        55,
        54,
        65,
        64,
        51,
        50,
        61,
        60,
        47,
        46,
        57,
        56,
        44,
        45,
        53,
        52,
        48,
        49,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        68,
        69,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        15,
        14,
        18,
        19,
        11,
        10,
        21,
        20,
        7,
        6,
        17,
        16,
        3,
        2,
        13,
        12,
        1,
        0,
        9,
        8,
        5,
        4,
        36,
        37,
        39,
        38,
        41,
        40,
        43,
        42,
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
        34,
        35
      },
      {
        60,
        61,
        56,
        57,
        64,
        65,
        52,
        53,
        62,
        63,
        48,
        49,
        58,
        59,
        44,
        45,
        54,
        55,
        47,
        46,
        50,
        51,
        74,
        75,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        87,
        86,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        17,
        16,
        12,
        13,
        21,
        20,
        8,
        9,
        18,
        19,
        4,
        5,
        14,
        15,
        0,
        1,
        10,
        11,
        2,
        3,
        6,
        7,
        30,
        31,
        33,
        32,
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
        61,
        60,
        57,
        56,
        65,
        64,
        53,
        52,
        63,
        62,
        49,
        48,
        59,
        58,
        45,
        44,
        55,
        54,
        46,
        47,
        51,
        50,
        75,
        74,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        86,
        87,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        16,
        17,
        13,
        12,
        20,
        21,
        9,
        8,
        19,
        18,
        5,
        4,
        15,
        14,
        1,
        0,
        11,
        10,
        3,
        2,
        7,
        6,
        31,
        30,
        32,
        33,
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
        62,
        63,
        64,
        65,
        58,
        59,
        60,
        61,
        54,
        55,
        56,
        57,
        50,
        51,
        52,
        53,
        46,
        47,
        48,
        49,
        45,
        44,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        66,
        67,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
        18,
        19,
        20,
        21,
        14,
        15,
        16,
        17,
        10,
        11,
        12,
        13,
        6,
        7,
        8,
        9,
        2,
        3,
        4,
        5,
        0,
        1,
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
        63,
        62,
        65,
        64,
        59,
        58,
        61,
        60,
        55,
        54,
        57,
        56,
        51,
        50,
        53,
        52,
        47,
        46,
        49,
        48,
        44,
        45,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        67,
        66,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
        19,
        18,
        21,
        20,
        15,
        14,
        17,
        16,
        11,
        10,
        13,
        12,
        7,
        6,
        9,
        8,
        3,
        2,
        5,
        4,
        1,
        0,
        34,
        35,
        37,
        36,
        39,
        38,
        41,
        40,
        43,
        42,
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
        64,
        65,
        60,
        61,
        62,
        63,
        56,
        57,
        58,
        59,
        52,
        53,
        54,
        55,
        48,
        49,
        50,
        51,
        44,
        45,
        46,
        47,
        76,
        77,
        78,
        79,
        80,
        81,
        82,
        83,
        84,
        85,
        86,
        87,
        67,
        66,
        68,
        69,
        70,
        71,
        72,
        73,
        74,
        75,
        21,
        20,
        16,
        17,
        18,
        19,
        12,
        13,
        14,
        15,
        8,
        9,
        10,
        11,
        4,
        5,
        6,
        7,
        0,
        1,
        2,
        3,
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
        65,
        64,
        61,
        60,
        63,
        62,
        57,
        56,
        59,
        58,
        53,
        52,
        55,
        54,
        49,
        48,
        51,
        50,
        45,
        44,
        47,
        46,
        77,
        76,
        79,
        78,
        81,
        80,
        83,
        82,
        85,
        84,
        87,
        86,
        66,
        67,
        69,
        68,
        71,
        70,
        73,
        72,
        75,
        74,
        20,
        21,
        17,
        16,
        19,
        18,
        13,
        12,
        15,
        14,
        9,
        8,
        11,
        10,
        5,
        4,
        7,
        6,
        1,
        0,
        3,
        2,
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
        66,
        67,
        69,
        68,
        86,
        87,
        71,
        70,
        84,
        85,
        73,
        72,
        82,
        83,
        75,
        74,
        80,
        81,
        77,
        76,
        78,
        79,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        23,
        22,
        24,
        25,
        43,
        42,
        26,
        27,
        41,
        40,
        28,
        29,
        39,
        38,
        30,
        31,
        37,
        36,
        32,
        33,
        35,
        34,
        1,
        0,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4
      },
      {
        67,
        66,
        68,
        69,
        87,
        86,
        70,
        71,
        85,
        84,
        72,
        73,
        83,
        82,
        74,
        75,
        81,
        80,
        76,
        77,
        79,
        78,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        22,
        23,
        25,
        24,
        42,
        43,
        27,
        26,
        40,
        41,
        29,
        28,
        38,
        39,
        31,
        30,
        36,
        37,
        33,
        32,
        34,
        35,
        0,
        1,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5
      },
      {
        68,
        69,
        70,
        71,
        67,
        66,
        72,
        73,
        87,
        86,
        74,
        75,
        85,
        84,
        76,
        77,
        83,
        82,
        78,
        79,
        81,
        80,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        24,
        25,
        27,
        26,
        22,
        23,
        29,
        28,
        42,
        43,
        31,
        30,
        40,
        41,
        33,
        32,
        38,
        39,
        34,
        35,
        36,
        37,
        4,
        5,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9
      },
      {
        69,
        68,
        71,
        70,
        66,
        67,
        73,
        72,
        86,
        87,
        75,
        74,
        84,
        85,
        77,
        76,
        82,
        83,
        79,
        78,
        80,
        81,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        25,
        24,
        26,
        27,
        23,
        22,
        28,
        29,
        43,
        42,
        30,
        31,
        41,
        40,
        32,
        33,
        39,
        38,
        35,
        34,
        37,
        36,
        5,
        4,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8
      },
      {
        70,
        71,
        72,
        73,
        68,
        69,
        74,
        75,
        67,
        66,
        76,
        77,
        87,
        86,
        78,
        79,
        85,
        84,
        80,
        81,
        83,
        82,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        26,
        27,
        29,
        28,
        24,
        25,
        31,
        30,
        22,
        23,
        33,
        32,
        42,
        43,
        34,
        35,
        40,
        41,
        36,
        37,
        38,
        39,
        8,
        9,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13
      },
      {
        71,
        70,
        73,
        72,
        69,
        68,
        75,
        74,
        66,
        67,
        77,
        76,
        86,
        87,
        79,
        78,
        84,
        85,
        81,
        80,
        82,
        83,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        27,
        26,
        28,
        29,
        25,
        24,
        30,
        31,
        23,
        22,
        32,
        33,
        43,
        42,
        35,
        34,
        41,
        40,
        37,
        36,
        39,
        38,
        9,
        8,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12
      },
      {
        72,
        73,
        74,
        75,
        70,
        71,
        76,
        77,
        68,
        69,
        78,
        79,
        67,
        66,
        80,
        81,
        87,
        86,
        82,
        83,
        85,
        84,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        28,
        29,
        31,
        30,
        26,
        27,
        33,
        32,
        24,
        25,
        34,
        35,
        22,
        23,
        36,
        37,
        42,
        43,
        38,
        39,
        40,
        41,
        12,
        13,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17
      },
      {
        73,
        72,
        75,
        74,
        71,
        70,
        77,
        76,
        69,
        68,
        79,
        78,
        66,
        67,
        81,
        80,
        86,
        87,
        83,
        82,
        84,
        85,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        29,
        28,
        30,
        31,
        27,
        26,
        32,
        33,
        25,
        24,
        35,
        34,
        23,
        22,
        37,
        36,
        43,
        42,
        39,
        38,
        41,
        40,
        13,
        12,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16
      },
      {
        74,
        75,
        76,
        77,
        72,
        73,
        78,
        79,
        70,
        71,
        80,
        81,
        68,
        69,
        82,
        83,
        67,
        66,
        84,
        85,
        87,
        86,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        30,
        31,
        33,
        32,
        28,
        29,
        34,
        35,
        26,
        27,
        36,
        37,
        24,
        25,
        38,
        39,
        22,
        23,
        40,
        41,
        42,
        43,
        16,
        17,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21
      },
      {
        75,
        74,
        77,
        76,
        73,
        72,
        79,
        78,
        71,
        70,
        81,
        80,
        69,
        68,
        83,
        82,
        66,
        67,
        85,
        84,
        86,
        87,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        31,
        30,
        32,
        33,
        29,
        28,
        35,
        34,
        27,
        26,
        37,
        36,
        25,
        24,
        39,
        38,
        23,
        22,
        41,
        40,
        43,
        42,
        17,
        16,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20
      },
      {
        76,
        77,
        78,
        79,
        74,
        75,
        80,
        81,
        72,
        73,
        82,
        83,
        70,
        71,
        84,
        85,
        68,
        69,
        86,
        87,
        67,
        66,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        32,
        33,
        34,
        35,
        30,
        31,
        36,
        37,
        28,
        29,
        38,
        39,
        26,
        27,
        40,
        41,
        24,
        25,
        42,
        43,
        22,
        23,
        20,
        21,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18
      },
      {
        77,
        76,
        79,
        78,
        75,
        74,
        81,
        80,
        73,
        72,
        83,
        82,
        71,
        70,
        85,
        84,
        69,
        68,
        87,
        86,
        66,
        67,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        33,
        32,
        35,
        34,
        31,
        30,
        37,
        36,
        29,
        28,
        39,
        38,
        27,
        26,
        41,
        40,
        25,
        24,
        43,
        42,
        23,
        22,
        21,
        20,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19
      },
      {
        78,
        79,
        80,
        81,
        76,
        77,
        82,
        83,
        74,
        75,
        84,
        85,
        72,
        73,
        86,
        87,
        70,
        71,
        66,
        67,
        68,
        69,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        35,
        34,
        36,
        37,
        32,
        33,
        38,
        39,
        30,
        31,
        40,
        41,
        28,
        29,
        42,
        43,
        26,
        27,
        22,
        23,
        24,
        25,
        19,
        18,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14
      },
      {
        79,
        78,
        81,
        80,
        77,
        76,
        83,
        82,
        75,
        74,
        85,
        84,
        73,
        72,
        87,
        86,
        71,
        70,
        67,
        66,
        69,
        68,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        34,
        35,
        37,
        36,
        33,
        32,
        39,
        38,
        31,
        30,
        41,
        40,
        29,
        28,
        43,
        42,
        27,
        26,
        23,
        22,
        25,
        24,
        18,
        19,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15
      },
      {
        80,
        81,
        82,
        83,
        78,
        79,
        84,
        85,
        76,
        77,
        86,
        87,
        74,
        75,
        66,
        67,
        72,
        73,
        69,
        68,
        70,
        71,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        53,
        52,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        55,
        54,
        37,
        36,
        38,
        39,
        35,
        34,
        40,
        41,
        32,
        33,
        42,
        43,
        30,
        31,
        22,
        23,
        28,
        29,
        24,
        25,
        26,
        27,
        15,
        14,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6,
        11,
        10
      },
      {
        81,
        80,
        83,
        82,
        79,
        78,
        85,
        84,
        77,
        76,
        87,
        86,
        75,
        74,
        67,
        66,
        73,
        72,
        68,
        69,
        71,
        70,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        52,
        53,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        54,
        55,
        36,
        37,
        39,
        38,
        34,
        35,
        41,
        40,
        33,
        32,
        43,
        42,
        31,
        30,
        23,
        22,
        29,
        28,
        25,
        24,
        27,
        26,
        14,
        15,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7,
        10,
        11
      },
      {
        82,
        83,
        84,
        85,
        80,
        81,
        86,
        87,
        78,
        79,
        66,
        67,
        76,
        77,
        69,
        68,
        74,
        75,
        71,
        70,
        72,
        73,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        57,
        56,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        51,
        50,
        39,
        38,
        40,
        41,
        37,
        36,
        42,
        43,
        35,
        34,
        22,
        23,
        32,
        33,
        24,
        25,
        30,
        31,
        26,
        27,
        28,
        29,
        11,
        10,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2,
        7,
        6
      },
      {
        83,
        82,
        85,
        84,
        81,
        80,
        87,
        86,
        79,
        78,
        67,
        66,
        77,
        76,
        68,
        69,
        75,
        74,
        70,
        71,
        73,
        72,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        56,
        57,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        50,
        51,
        38,
        39,
        41,
        40,
        36,
        37,
        43,
        42,
        34,
        35,
        23,
        22,
        33,
        32,
        25,
        24,
        31,
        30,
        27,
        26,
        29,
        28,
        10,
        11,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3,
        6,
        7
      },
      {
        84,
        85,
        86,
        87,
        82,
        83,
        66,
        67,
        80,
        81,
        69,
        68,
        78,
        79,
        71,
        70,
        76,
        77,
        73,
        72,
        74,
        75,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        61,
        60,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        47,
        46,
        41,
        40,
        42,
        43,
        39,
        38,
        22,
        23,
        37,
        36,
        24,
        25,
        35,
        34,
        26,
        27,
        32,
        33,
        28,
        29,
        30,
        31,
        7,
        6,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0,
        3,
        2
      },
      {
        85,
        84,
        87,
        86,
        83,
        82,
        67,
        66,
        81,
        80,
        68,
        69,
        79,
        78,
        70,
        71,
        77,
        76,
        72,
        73,
        75,
        74,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        60,
        61,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        46,
        47,
        40,
        41,
        43,
        42,
        38,
        39,
        23,
        22,
        36,
        37,
        25,
        24,
        34,
        35,
        27,
        26,
        33,
        32,
        29,
        28,
        31,
        30,
        6,
        7,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1,
        2,
        3
      },
      {
        86,
        87,
        66,
        67,
        84,
        85,
        69,
        68,
        82,
        83,
        71,
        70,
        80,
        81,
        73,
        72,
        78,
        79,
        75,
        74,
        76,
        77,
        47,
        46,
        51,
        50,
        55,
        54,
        59,
        58,
        63,
        62,
        65,
        64,
        60,
        61,
        56,
        57,
        52,
        53,
        48,
        49,
        44,
        45,
        43,
        42,
        22,
        23,
        41,
        40,
        24,
        25,
        39,
        38,
        26,
        27,
        37,
        36,
        28,
        29,
        35,
        34,
        30,
        31,
        32,
        33,
        3,
        2,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
        21,
        20,
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        1,
        0
      },
      {
        87,
        86,
        67,
        66,
        85,
        84,
        68,
        69,
        83,
        82,
        70,
        71,
        81,
        80,
        72,
        73,
        79,
        78,
        74,
        75,
        77,
        76,
        46,
        47,
        50,
        51,
        54,
        55,
        58,
        59,
        62,
        63,
        64,
        65,
        61,
        60,
        57,
        56,
        53,
        52,
        49,
        48,
        45,
        44,
        42,
        43,
        23,
        22,
        40,
        41,
        25,
        24,
        38,
        39,
        27,
        26,
        36,
        37,
        29,
        28,
        34,
        35,
        31,
        30,
        33,
        32,
        2,
        3,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
        20,
        21,
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        0,
        1
      }
    }
  |>,
  "fusion" -> <|
    "identity" -> "A1p",
    "irreps" -> {
      "A1p",
      "A2p",
      "E1p",
      "E2p",
      "E3p",
      "E4p",
      "E5p",
      "A1pp",
      "A2pp",
      "E1pp",
      "E2pp",
      "E3pp",
      "E4pp",
      "E5pp",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h",
      "E19h",
      "E21h"
    },
    "kind" -> "table",
    "n_irreps" -> 25,
    "products" -> {
      <|
        "a" -> "A1p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_21/2",
        "terms" -> {<|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_21/2",
        "terms" -> {<|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_19/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_3/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5p",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_21/2",
        "terms" -> {<|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_21/2",
        "terms" -> {<|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_3/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_19/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_21/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E21h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5pp",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E1h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_1''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E1pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_2' + E_1''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_2' + E_3''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_4' + E_3''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_4' + E_5''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5' + E_5''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5' + E_4''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3' + E_4''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3' + E_2''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1' + E_2''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_1' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E1p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E3h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_3''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E3pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_4' + E_1''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_2' + E_5''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5' + E_3''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_4' + E_4''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3' + E_5''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5' + E_2''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1' + E_4''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E3p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_1' + E_2''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E5h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_5''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E5pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5' + E_1''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_2' + E_4''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3' + E_3''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_4' + E_2''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1' + E_5''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E5p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1' + E_4''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_3' + E_2''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E7h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_4''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E4pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3' + E_1''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_2' + E_2''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1' + E_3''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_4' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E4p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1' + E_5''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_5' + E_2''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_3' + E_4''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E9h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_2''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1' + E_1''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_2' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E2p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1' + E_3''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_4' + E_2''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3' + E_5''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_5' + E_4''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E11h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + A_1'' + A_2''",
        "symmetric" -> {
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        },
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1' + E_1''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_2' + E_2''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3' + E_3''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_4' + E_4''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_5' + E_5''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E13h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_2''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3' + E_1''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_2' + E_4''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_5' + E_3''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_4' + E_5''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E15h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_4''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E4pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5' + E_1''",
        "terms" -> {<|"irrep" -> "E5p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_2' + E_5''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_4' + E_3''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E17h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_5''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E5pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E5pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E17h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_4' + E_1''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_2' + E_3''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E19h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_3''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E3pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E19h",
        "b" -> "E21h",
        "diagonal" -> False,
        "display" -> "E_2' + E_1''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E21h",
        "diagonal" -> True,
        "display" -> "{A_1'} + A_2' + E_1''",
        "symmetric" -> {<|"irrep" -> "A2p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1p", "mult" -> 1|>,
          <|"irrep" -> "A2p", "mult" -> 1|>,
          <|"irrep" -> "E1pp", "mult" -> 1|>
        }
      |>
    },
    "vector_products" -> "rotation/D11h#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_11 : Q_8",
    "alternative_names" -> {},
    "altmann_T" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {"C11", "bC112", "C113", "bC114", "C115"},
        {"bC11", "C112", "bC113", "C114", "bC115"},
        {"C2", "sv"},
        {"sh"},
        {"S11", "bS11", "S119", "bS119", "S113", "bS113", "S117", "bS117", "S115", "bS115"}
      },
      "induced_class_orbits" -> {
        {"E"},
        {"bE"},
        {"C11"},
        {"bC11"},
        {"C112"},
        {"bC112"},
        {"C113"},
        {"bC113"},
        {"C114"},
        {"bC114"},
        {"C115"},
        {"bC115"},
        {"C2"},
        {"sh"},
        {"S11"},
        {"bS11"},
        {"S119"},
        {"bS119"},
        {"S113"},
        {"bS113"},
        {"S117"},
        {"bS117"},
        {"S115"},
        {"bS115"},
        {"sv"}
      },
      "induced_irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p"},
        {"E2p"},
        {"E3p"},
        {"E4p"},
        {"E5p"},
        {"A1pp"},
        {"A2pp"},
        {"E1pp"},
        {"E2pp"},
        {"E3pp"},
        {"E4pp"},
        {"E5pp"},
        {"E1h"},
        {"E3h"},
        {"E5h"},
        {"E7h"},
        {"E9h"},
        {"E11h"},
        {"E13h"},
        {"E15h"},
        {"E17h"},
        {"E19h"},
        {"E21h"}
      },
      "induced_order" -> 44,
      "inner_order" -> 44,
      "irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p", "E2p", "E3p", "E4p", "E5p"},
        {"A1pp", "A2pp"},
        {"E1pp", "E2pp", "E3pp", "E4pp", "E5pp"},
        {"E1h", "E3h", "E5h", "E7h", "E9h", "E13h", "E15h", "E17h", "E19h", "E21h"},
        {"E11h"}
      },
      "order" -> 880,
      "outer_order" -> 20
    |>,
    "center" -> <|
      "double_class" -> "2C1",
      "index" -> 44,
      "node" -> "n01",
      "order" -> 2,
      "symbol" -> "2C_1"
    |>,
    "centralizer" -> <|"normalizer_index" -> 44, "symbol" -> "2C_i"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "2C11",
      "index" -> 4,
      "node" -> "n07",
      "order" -> 22,
      "symbol" -> "2C_11"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/D11h#",
    "gap_smallgroup_id" -> {88, 3},
    "hermann_mauguin" -> "^d-22m2",
    "hk" -> <|"H" -> "2D_22", "K" -> "2D_11"|>,
    "normalizer" -> <|"index" -> 2, "symbol" -> "2D_22h"|>,
    "order" -> 88,
    "product_form" -> <|
      "count" -> <|"direct" -> 0, "semidirect" -> 1|>,
      "decomposable" -> True,
      "direct" -> {},
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C112", "C114", "E", "bC11", "bC113", "bC115"},
            "class_size" -> 1,
            "double_class" -> "C11",
            "node" -> "n06",
            "order" -> 11,
            "symbol" -> "C_11"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bE", "sh", "sv"},
            "class_size" -> 11,
            "double_class" -> "2C2v",
            "node" -> "n05",
            "order" -> 8,
            "symbol" -> "2C_2v"
          |>,
          "symbol" -> "C_11 : 2C_2v"
        |>
      },
      "su2_subgroup" -> <|
        "double_class" -> "2D11",
        "improper_complements" -> {},
        "index" -> 2,
        "node" -> "n08",
        "symbol" -> "2D_11"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {}, "order" -> 1|>,
    "su2_subgroup" -> "2D_11",
    "symbol" -> "2D_11h",
    "symmetry_number" -> "rotation/D11h#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/D11h#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 4, "poly" -> <|"2" -> 1|>|>,
        <|"degree" -> 44, "poly" -> <|"0" -> 1, "44" -> 1|>|>,
        <|"degree" -> 46, "poly" -> <|"1" -> 1, "45" -> -1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {4, 44},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 88,
      "relation" -> <|
        "degree" -> 92,
        "terms" -> {
          <|"exponents" -> {0, 0, 2}, "value" -> 1|>,
          <|"exponents" -> {1, 2, 0}, "value" -> -1|>,
          <|"exponents" -> {23, 0, 0}, "value" -> 4|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 44, "poly" -> <|"0" -> 1, "44" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "A_2'",
          "irrep_id" -> "A2p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 22, "poly" -> <|"0" -> 1, "22" -> -1|>|>,
            <|"degree" -> 24, "poly" -> <|"1" -> 1, "23" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "A_1''",
          "irrep_id" -> "A1pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 22, "poly" -> <|"0" -> 1, "22" -> 1|>|>,
            <|"degree" -> 24, "poly" -> <|"1" -> 1, "23" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp"
        |>
      },
      "type" -> "D_24"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_21/2",
          "irrep_id" -> "E21h"
        |>
      },
      "levels" -> {}
    |>,
    "vector_pairs" -> "rotation/D11h#/invariants/vector_pairs"
  |>,
  "jj_configurations" -> <|
    "levels" -> {
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E1h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E3h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E5h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E7h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E9h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E11h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E11h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E13h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E13h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E15h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E15h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E17h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E17h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E19h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E19h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E21h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E21h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1p", "multiplicity" -> 1|>}|>
        }
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2D11h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 2,
        "level" -> "E1h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E3pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E5h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E5pp", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E7h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E4pp", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E9h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E2pp", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 1, 1, 1}|>,
          "polar" -> <|"count" -> {1, 0, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E11h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "A1pp", "multiplicity" -> 1|>,
            <|"irrep" -> "A2pp", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {0, 1, 2}, "polar" -> {1}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {1, 1, 1, 1, 1}|>,
          "polar" -> <|"count" -> {1, 1, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {1, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {1, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E13h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E2pp", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 1,
          "first_rank_splitting" -> 1,
          "g_matrix_rank" -> 1,
          "octupolar" -> 0,
          "operator_span" -> 1,
          "splits_first_order" -> <|"axial" -> {1, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 1, 1, 1}|>,
          "polar" -> <|"count" -> {1, 0, 1, 1, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E15h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E4pp", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E17h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E5pp", "multiplicity" -> 1|>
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
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E19h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E3pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E21h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 1|>,
            <|"irrep" -> "A2p", "multiplicity" -> 1|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}|>
        |>
      |>,
      <|
        "dimension" -> 4,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1p", "multiplicity" -> 2|>,
            <|"irrep" -> "A2p", "multiplicity" -> 2|>,
            <|"irrep" -> "E2p", "multiplicity" -> 2|>,
            <|"irrep" -> "E1pp", "multiplicity" -> 3|>,
            <|"irrep" -> "E3pp", "multiplicity" -> 1|>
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
            "denominator" -> {2, 11},
            "numerator" -> {0, 5, 0, 3, 0, 0, 0, 0, 1, 0, 5, 0, 2}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {2, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 5}|>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/D11h#/orbifold",
  "schema" -> "point-group-atlas/double/group/1",
  "spin_orbit_levels" -> <|
    "levels" -> {
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {<|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_1'",
        "orbital_id" -> "A1p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {<|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_2'",
        "orbital_id" -> "A2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_1'",
        "orbital_id" -> "E1p",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_2'",
        "orbital_id" -> "E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4'",
        "orbital_id" -> "E4p",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_5'",
        "orbital_id" -> "E5p",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {<|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {<|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_1''",
        "orbital_id" -> "E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "A_1'", "irrep_id" -> "A1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2'", "irrep_id" -> "A2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3''",
        "orbital_id" -> "E3pp",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5'", "irrep_id" -> "E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5''", "irrep_id" -> "E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_5''",
        "orbital_id" -> "E5pp",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
                "irrep" -> "E_1/2",
                "irrep_id" -> "E1h",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> -1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_1'",
            "orbital_id" -> "A1p"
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
                "irrep" -> "E_19/2",
                "irrep_id" -> "E19h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_21/2",
                "irrep_id" -> "E21h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1'",
            "orbital_id" -> "E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_21/2",
                "irrep_id" -> "E21h",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "p_z", "twoMs" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> -1, "function" -> "p_z", "twoMs" -> -1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_2''",
            "orbital_id" -> "A2pp"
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
                "irrep" -> "E_1/2",
                "irrep_id" -> "E1h",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> -1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> 1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_1'",
            "orbital_id" -> "A1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_3/2",
                "irrep_id" -> "E3h",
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
                "irrep" -> "E_5/2",
                "irrep_id" -> "E5h",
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
            "orbital" -> "E_2'",
            "orbital_id" -> "E2p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_1/2",
                "irrep_id" -> "E1h",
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
                "irrep" -> "E_3/2",
                "irrep_id" -> "E3h",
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
            "orbital" -> "E_1''",
            "orbital_id" -> "E1pp"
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
                "irrep" -> "E_19/2",
                "irrep_id" -> "E19h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_21/2",
                "irrep_id" -> "E21h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1'",
            "orbital_id" -> "E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_15/2",
                "irrep_id" -> "E15h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_3'",
            "orbital_id" -> "E3p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_21/2",
                "irrep_id" -> "E21h",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "f_z3", "twoMs" -> 1|>}, "mu" -> 1|>,
                  <|"components" -> {<|"c" -> -1, "function" -> "f_z3", "twoMs" -> -1|>}, "mu" -> 2|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_2''",
            "orbital_id" -> "A2pp"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_19/2",
                "irrep_id" -> "E19h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_2''",
            "orbital_id" -> "E2pp"
          |>
        },
        "shell" -> "f"
      |>
    }
  |>,
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 27,
      "residues" -> {
        <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "residues" -> {1, 26}|>,
        <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "residues" -> {3, 24}|>,
        <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "residues" -> {5, 22}|>,
        <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "residues" -> {7, 20}|>,
        <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "residues" -> {9, 18}|>,
        <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "residues" -> {11, 16}|>,
        <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "residues" -> {13, 14}|>,
        <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "residues" -> {12, 15}|>,
        <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "residues" -> {10, 17}|>,
        <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "residues" -> {2, 8, 19, 25}|>,
        <|"irrep" -> "E_21/2", "irrep_id" -> "E21h", "residues" -> {4, 6, 21, 23}|>
      }
    |>,
    "closed_form" -> <|
      "abelian_index" -> 2,
      "abelian_part" -> "2C_Nh",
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
          "formula" -> "floor(2J/44) + floor((2J+1)/44) + 1",
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "formula" -> "floor((2J+3)/44) + floor((2J+41)/44)",
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "formula" -> "floor((2J+5)/44) + floor((2J+39)/44)",
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "formula" -> "floor((2J+7)/44) + floor((2J+37)/44)",
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "formula" -> "floor((2J+9)/44) + floor((2J+35)/44)",
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|"formula" -> "floor((2J+11)/22)", "irrep" -> "E_11/2", "irrep_id" -> "E11h"|>,
        <|
          "formula" -> "floor((2J+13)/44) + floor((2J+31)/44)",
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "formula" -> "floor((2J+15)/44) + floor((2J+29)/44)",
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "formula" -> "floor((2J+17)/44) + floor((2J+27)/44)",
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "formula" -> "floor((2J+19)/44) + floor((2J+25)/44)",
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>,
        <|
          "formula" -> "floor((2J+21)/44) + floor((2J+23)/44)",
          "irrep" -> "E_21/2",
          "irrep_id" -> "E21h"
        |>
      },
      "parity_label_map" -> <|
        "E_1/2" -> "E_21/2",
        "E_11/2" -> "E_11/2",
        "E_13/2" -> "E_9/2",
        "E_15/2" -> "E_7/2",
        "E_17/2" -> "E_5/2",
        "E_19/2" -> "E_3/2",
        "E_21/2" -> "E_1/2",
        "E_3/2" -> "E_19/2",
        "E_5/2" -> "E_17/2",
        "E_7/2" -> "E_15/2",
        "E_9/2" -> "E_13/2"
      |>,
      "parity_rule" -> "D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity",
      "structure_theorem" -> "A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>"
    |>,
    "enumerated" -> <|
      "block_count" -> 66,
      "blocks" -> {
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "dim" -> 2,
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 9,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 11,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 13,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 15,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 17,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 19|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h",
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
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h",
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
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h",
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
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h",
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
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 9,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 11,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 13,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 15,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 17,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> 19|>}, "mu" -> 2|>
          }
        |>,
        <|
          "dim" -> 2,
          "irrep" -> "E_21/2",
          "irrep_id" -> "E21h",
          "kappa" -> 1,
          "kind" -> "partner_pair",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> -21|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> 21|>}, "mu" -> 2|>
          }
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 44},
      "numerators" -> {
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "E_21/2",
          "irrep_id" -> "E21h"
        |>
      }
    |>,
    "integer_J" -> "rotation/D11h#/subduction_basis",
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 1,
    "count" -> 12,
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
        "normalizer_order" -> 88,
        "preimage_node" -> "n01",
        "subgroup" -> <|"double_class" -> "C1", "index" -> 88, "order" -> 1, "symbol" -> "C_1"|>,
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
          71,
          72,
          73,
          74,
          75,
          76,
          77,
          78,
          79,
          80,
          81,
          82,
          83,
          84,
          85,
          86,
          87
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
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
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
            "irrep" -> "E21h",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 2|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 44, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {
          0,
          2,
          4,
          6,
          8,
          10,
          12,
          14,
          16,
          18,
          20,
          22,
          24,
          26,
          28,
          30,
          32,
          34,
          36,
          38,
          40,
          42,
          44,
          46,
          48,
          50,
          52,
          54,
          56,
          58,
          60,
          62,
          64,
          66,
          68,
          70,
          72,
          74,
          76,
          78,
          80,
          82,
          84,
          86
        },
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/0/subduction"
      |>,
      <|
        "class_size" -> 11,
        "elements" -> {0, 1, 22, 23},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 22, 23},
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
              "g_index" -> 22,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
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
            "irrep" -> "E21h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 22, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 44, 45},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 44, 45},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 44,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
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
            "irrep" -> "E21h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 22, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "class_size" -> 11,
        "elements" -> {0, 1, 66, 67},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 66, 67},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 66,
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
                "N" -> 2,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E21h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 22, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/3/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 22, 23, 66, 67, 45, 44},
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
                "g_index" -> 22,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "sv",
                "g_index" -> 66,
                "g_symbol" -> "sigma_v",
                "h_index" -> 4,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E1h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E3h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E5h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E7h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E9h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E11h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E13h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E15h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E17h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E19h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 2,
                    "irrep" -> "E1h",
                    "kappa" -> 1,
                    "partners" -> {
                      <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E21h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/4/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 11,
        "elements" -> {0, 1, 22, 23, 44, 45, 66, 67},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 8,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 22, 23, 44, 45, 66, 67},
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
              "g_index" -> 22,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 44,
              "g_symbol" -> "sigma_h",
              "h_index" -> 4,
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
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {<|"e" -> -1 Exp[2 Pi I/4], "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E21h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2v", "index" -> 11, "order" -> 8, "symbol" -> "2C_2v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/4/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 19, 21},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 3, 6, 11, 14, 19, 21, 16, 13, 8, 5},
          "setting" -> {
            <|
              "g_class" -> "bC11",
              "g_index" -> 3,
              "g_symbol" -> "bar C_11",
              "h_index" -> 1,
              "h_symbol" -> "C_11"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
        "preimage_node" -> "n07",
        "subgroup" -> <|"double_class" -> "C11", "index" -> 8, "order" -> 11, "symbol" -> "C_11"|>,
        "transversal" -> {0, 1, 22, 23, 44, 45, 66, 67}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 20, 21, 16, 17, 12, 13, 8, 9, 4, 5},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C11",
              "g_index" -> 2,
              "g_symbol" -> "C_11",
              "h_index" -> 2,
              "h_symbol" -> "C_11"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
            "terms" -> {
              <|"irrep" -> "1E7h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {
              <|"irrep" -> "1E9h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A11h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {<|"irrep" -> "A11h", "multiplicity" -> 2|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {
              <|"irrep" -> "1E9h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {
              <|"irrep" -> "1E7h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "1E5h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E3h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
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
            "irrep" -> "E21h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C11", "index" -> 4, "order" -> 22, "symbol" -> "2C_11"|>,
        "transversal" -> {0, 22, 44, 66},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/5/subduction"
      |>,
      <|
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
          43
        },
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 44,
          "determined" -> True,
          "distinct_subductions" -> 1,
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
            25,
            24,
            26,
            27,
            29,
            28,
            30,
            31,
            33,
            32,
            35,
            34,
            36,
            37,
            39,
            38,
            40,
            41,
            43,
            42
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
              "g_class" -> "C11",
              "g_index" -> 2,
              "g_symbol" -> "C_11",
              "h_index" -> 2,
              "h_symbol" -> "C_11"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 22,
              "g_symbol" -> "C_2",
              "h_index" -> 22,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {
              <|"irrep" -> "1E11h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E11h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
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
            "irrep" -> "E21h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D11", "index" -> 2, "order" -> 44, "symbol" -> "2D_11"|>,
        "transversal" -> {0, 44},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/6/subduction"
      |>,
      <|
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
          65
        },
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {
            0,
            1,
            2,
            3,
            6,
            7,
            10,
            11,
            14,
            15,
            18,
            19,
            20,
            21,
            16,
            17,
            12,
            13,
            8,
            9,
            4,
            5,
            44,
            45,
            46,
            47,
            50,
            51,
            54,
            55,
            58,
            59,
            62,
            63,
            64,
            65,
            60,
            61,
            56,
            57,
            52,
            53,
            48,
            49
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
              "g_class" -> "C11",
              "g_index" -> 2,
              "g_symbol" -> "C_11",
              "h_index" -> 2,
              "h_symbol" -> "C_11"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 44,
              "g_symbol" -> "sigma_h",
              "h_index" -> 22,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E1hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E1h",
            "terms" -> {
              <|"irrep" -> "E1hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E1hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E3hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E3h",
            "terms" -> {
              <|"irrep" -> "E3hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E3hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E5hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5h",
            "terms" -> {
              <|"irrep" -> "E5hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E5hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E7hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7h",
            "terms" -> {
              <|"irrep" -> "E7hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E7hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E9hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {
              <|"irrep" -> "E9hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E9hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E11hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E11hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {
              <|"irrep" -> "E11hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E11hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E13hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E13hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {
              <|"irrep" -> "E13hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E13hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E15hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E15hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {
              <|"irrep" -> "E15hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E15hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E17hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E17hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "E17hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E17hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E19hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E19hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {
              <|"irrep" -> "E19hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E19hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E21hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E21hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E21h",
            "terms" -> {
              <|"irrep" -> "E21hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E21hpp", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C11h", "index" -> 2, "order" -> 44, "symbol" -> "2C_11h"|>,
        "transversal" -> {0, 22},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/7/subduction"
      |>,
      <|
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
          66,
          67,
          68,
          69,
          70,
          71,
          72,
          73,
          74,
          75,
          76,
          77,
          78,
          79,
          80,
          81,
          82,
          83,
          84,
          85,
          86,
          87
        },
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 44,
          "determined" -> True,
          "distinct_subductions" -> 1,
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
            66,
            67,
            68,
            69,
            71,
            70,
            72,
            73,
            75,
            74,
            76,
            77,
            79,
            78,
            80,
            81,
            83,
            82,
            84,
            85,
            87,
            86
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
              "g_class" -> "C11",
              "g_index" -> 2,
              "g_symbol" -> "C_11",
              "h_index" -> 2,
              "h_symbol" -> "C_11"
            |>,
            <|
              "g_class" -> "sv",
              "g_index" -> 66,
              "g_symbol" -> "sigma_v",
              "h_index" -> 22,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E11h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E11h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/4], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {
              <|"irrep" -> "1E11h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E11h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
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
            "irrep" -> "E21h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C11v", "index" -> 2, "order" -> 44, "symbol" -> "2C_11v"|>,
        "transversal" -> {0, 22},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/8/subduction"
      |>,
      <|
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
          71,
          72,
          73,
          74,
          75,
          76,
          77,
          78,
          79,
          80,
          81,
          82,
          83,
          84,
          85,
          86,
          87
        },
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 44,
          "determined" -> True,
          "distinct_subductions" -> 1,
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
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
              "g_class" -> "C11",
              "g_index" -> 2,
              "g_symbol" -> "C_11",
              "h_index" -> 2,
              "h_symbol" -> "C_11"
            |>,
            <|
              "g_class" -> "C2",
              "g_index" -> 22,
              "g_symbol" -> "C_2",
              "h_index" -> 22,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 44,
              "g_symbol" -> "sigma_h",
              "h_index" -> 44,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 88,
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
            "irrep" -> "E1h",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
            "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E11h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {<|"irrep" -> "E11h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E13h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E13h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E15h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {<|"irrep" -> "E15h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E17h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E17h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E19h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E19h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E21h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E21h",
            "terms" -> {<|"irrep" -> "E21h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D11h", "index" -> 1, "order" -> 88, "symbol" -> "2D_11h"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/D11h#/subduction_embeddings/embeddings/9/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 1
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2D_11h/standard"|>,
    "integer_J" -> "rotation/D11h#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "E11h" -> 2,
          "E13h" -> 2,
          "E15h" -> 2,
          "E17h" -> 2,
          "E19h" -> 2,
          "E1h" -> 2,
          "E21h" -> 2,
          "E3h" -> 2,
          "E5h" -> 2,
          "E7h" -> 2,
          "E9h" -> 2
        |>,
        "residues" -> {
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 2,
            "E21h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        },
        "table" -> {
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 0,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 0,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 1,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 1,
            "E21h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "E11h" -> 2,
          "E13h" -> 2,
          "E15h" -> 2,
          "E17h" -> 2,
          "E19h" -> 2,
          "E1h" -> 2,
          "E21h" -> 2,
          "E3h" -> 2,
          "E5h" -> 2,
          "E7h" -> 2,
          "E9h" -> 2
        |>,
        "residues" -> {
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 2,
            "E21h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        },
        "table" -> {
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 0,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 0,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 0,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 0,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 0,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 0
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 0,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 0,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 0,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 0,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 1,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 1,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 1,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 1,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 1
          |>,
          <|
            "E11h" -> 1,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 1,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 1,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 1,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 1,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E19h" -> 2,
            "E1h" -> 2,
            "E21h" -> 1,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        }
      |>
    |>,
    "period" -> 22,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 11,
      "double_classes_by_order" -> <|"1" -> 1, "11" -> 1, "2" -> 1, "22" -> 1, "4" -> 2, "44" -> 3, "8" -> 1, "88" -> 1|>,
      "g_classes" -> 12,
      "g_classes_by_order" -> <|"1" -> 1, "11" -> 1, "2" -> 1, "22" -> 1, "4" -> 3, "44" -> 3, "8" -> 1, "88" -> 1|>,
      "subgroups" -> 42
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
        "index" -> 11,
        "lower" -> "n00",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 19, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n02",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n03",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 44, 45}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n01",
        "upper" -> "n04",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 11,
        "lower" -> "n01",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21}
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
          "lower_elements" -> {0, 1, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 22, 23, 44, 45, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 11,
        "lower" -> "n02",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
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
            43
          }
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
          "lower_elements" -> {0, 1, 44, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 22, 23, 44, 45, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 11,
        "lower" -> "n03",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 44, 45},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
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
            65
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 66, 67},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"},
          "upper_elements" -> {0, 1, 22, 23, 44, 45, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 11,
        "lower" -> "n04",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 66, 67},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"},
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
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 11,
        "lower" -> "n05",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 22, 23, 44, 45, 66, 67},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "sigma_h", "bar sigma_h", "sigma_v", "bar sigma_v"},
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 19, 21},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar C_11",
            "bar C_11^10",
            "C_11^2",
            "C_11^9",
            "bar C_11^3",
            "bar C_11^8",
            "C_11^4",
            "C_11^7",
            "bar C_11^5",
            "bar C_11^6"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6"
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
            43
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n07",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6"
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
            65
          }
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
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6"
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
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {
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
            43
          },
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                0
              },
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          }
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
          "lower_elements" -> {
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
            65
          },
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6",
            "sigma_h",
            "bar sigma_h",
            "S_11",
            "bar S_11",
            "S_11^21",
            "bar S_11^21",
            "S_11^13",
            "bar S_11^13",
            "S_11^9",
            "bar S_11^9",
            "S_11^3",
            "bar S_11^3",
            "S_11^19",
            "bar S_11^19",
            "S_11^15",
            "bar S_11^15",
            "S_11^7",
            "bar S_11^7",
            "S_11^5",
            "bar S_11^5",
            "S_11^17",
            "bar S_11^17"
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n10",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {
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
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_11",
            "bar C_11",
            "C_11^10",
            "bar C_11^10",
            "C_11^2",
            "bar C_11^2",
            "C_11^9",
            "bar C_11^9",
            "C_11^3",
            "bar C_11^3",
            "C_11^8",
            "bar C_11^8",
            "C_11^4",
            "bar C_11^4",
            "C_11^7",
            "bar C_11^7",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v"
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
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
        "index" -> 88,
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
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
        "index" -> 44,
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 22, 23}, "node" -> "n02"|>,
        "class_size" -> 11,
        "double_class" -> "2C2",
        "double_symbol" -> "2C_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 22, 23}|>,
            <|"conjugator" -> 20, "conjugator_symbol" -> "C_11^6", "elements" -> {0, 1, 24, 25}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_11", "elements" -> {0, 1, 26, 27}|>,
            <|"conjugator" -> 16, "conjugator_symbol" -> "C_11^7", "elements" -> {0, 1, 28, 29}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_11^2", "elements" -> {0, 1, 30, 31}|>,
            <|"conjugator" -> 12, "conjugator_symbol" -> "C_11^8", "elements" -> {0, 1, 32, 33}|>,
            <|"conjugator" -> 10, "conjugator_symbol" -> "C_11^3", "elements" -> {0, 1, 34, 35}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_11^9", "elements" -> {0, 1, 36, 37}|>,
            <|"conjugator" -> 14, "conjugator_symbol" -> "C_11^4", "elements" -> {0, 1, 38, 39}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_11^10", "elements" -> {0, 1, 40, 41}|>,
            <|"conjugator" -> 18, "conjugator_symbol" -> "C_11^5", "elements" -> {0, 1, 42, 43}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bE"},
            "elements" -> {0, 1, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 22,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 22, 23, 44, 45, 66, 67}, "node" -> "n05"|>,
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
            65
          },
          "node" -> "n09"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 44, 45}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "sh"},
            "elements" -> {0, 1, 44, 45},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 22,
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 66, 67}, "node" -> "n04"|>,
        "class_size" -> 11,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 66, 67}|>,
            <|"conjugator" -> 20, "conjugator_symbol" -> "C_11^6", "elements" -> {0, 1, 68, 69}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_11", "elements" -> {0, 1, 70, 71}|>,
            <|"conjugator" -> 16, "conjugator_symbol" -> "C_11^7", "elements" -> {0, 1, 72, 73}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_11^2", "elements" -> {0, 1, 74, 75}|>,
            <|"conjugator" -> 12, "conjugator_symbol" -> "C_11^8", "elements" -> {0, 1, 76, 77}|>,
            <|"conjugator" -> 10, "conjugator_symbol" -> "C_11^3", "elements" -> {0, 1, 78, 79}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_11^9", "elements" -> {0, 1, 80, 81}|>,
            <|"conjugator" -> 14, "conjugator_symbol" -> "C_11^4", "elements" -> {0, 1, 82, 83}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_11^10", "elements" -> {0, 1, 84, 85}|>,
            <|"conjugator" -> 18, "conjugator_symbol" -> "C_11^5", "elements" -> {0, 1, 86, 87}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "sv"},
            "elements" -> {0, 1, 66, 67},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 22,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 22, 23, 44, 45, 66, 67}, "node" -> "n05"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 11,
        "double_class" -> "2C2v",
        "double_symbol" -> "2C_2v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 22, 23, 44, 45, 66, 67}
            |>,
            <|
              "conjugator" -> 20,
              "conjugator_symbol" -> "C_11^6",
              "elements" -> {0, 1, 24, 25, 44, 45, 68, 69}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_11",
              "elements" -> {0, 1, 26, 27, 44, 45, 70, 71}
            |>,
            <|
              "conjugator" -> 16,
              "conjugator_symbol" -> "C_11^7",
              "elements" -> {0, 1, 28, 29, 44, 45, 72, 73}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_11^2",
              "elements" -> {0, 1, 30, 31, 44, 45, 74, 75}
            |>,
            <|
              "conjugator" -> 12,
              "conjugator_symbol" -> "C_11^8",
              "elements" -> {0, 1, 32, 33, 44, 45, 76, 77}
            |>,
            <|
              "conjugator" -> 10,
              "conjugator_symbol" -> "C_11^3",
              "elements" -> {0, 1, 34, 35, 44, 45, 78, 79}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_11^9",
              "elements" -> {0, 1, 36, 37, 44, 45, 80, 81}
            |>,
            <|
              "conjugator" -> 14,
              "conjugator_symbol" -> "C_11^4",
              "elements" -> {0, 1, 38, 39, 44, 45, 82, 83}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_11^10",
              "elements" -> {0, 1, 40, 41, 44, 45, 84, 85}
            |>,
            <|
              "conjugator" -> 18,
              "conjugator_symbol" -> "C_11^5",
              "elements" -> {0, 1, 42, 43, 44, 45, 86, 87}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bE", "sh", "sv"},
            "elements" -> {0, 1, 22, 23, 44, 45, 66, 67},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "sigma_h", "bar sigma_h", "sigma_v", "bar sigma_v"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 11,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 22, 23, 44, 45, 66, 67}, "node" -> "n05"|>,
        "normalizer_order" -> 8,
        "order" -> 8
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
            65
          },
          "node" -> "n09"
        |>,
        "class_size" -> 1,
        "double_class" -> "C11",
        "double_symbol" -> "C_11",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 19, 21}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C112", "C114", "E", "bC11", "bC113", "bC115"},
            "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16, 19, 21},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar C_11",
              "bar C_11^10",
              "C_11^2",
              "C_11^9",
              "bar C_11^3",
              "bar C_11^8",
              "C_11^4",
              "C_11^7",
              "bar C_11^5",
              "bar C_11^6"
            }
          |>
        |>,
        "id" -> "n06",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 11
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
            65
          },
          "node" -> "n09"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C11",
        "double_symbol" -> "2C_11",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C11", "C112", "C113", "C114", "C115", "E", "bC11", "bC112", "bC113", "bC114", "bC115", "bE"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_11",
              "bar C_11",
              "C_11^10",
              "bar C_11^10",
              "C_11^2",
              "bar C_11^2",
              "C_11^9",
              "bar C_11^9",
              "C_11^3",
              "bar C_11^3",
              "C_11^8",
              "bar C_11^8",
              "C_11^4",
              "bar C_11^4",
              "C_11^7",
              "bar C_11^7",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6"
            }
          |>
        |>,
        "id" -> "n07",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 22
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2D11",
        "double_symbol" -> "2D_11",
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
                43
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C11", "C112", "C113", "C114", "C115", "C2", "E", "bC11", "bC112", "bC113", "bC114", "bC115", "bE"},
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
              43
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_11",
              "bar C_11",
              "C_11^10",
              "bar C_11^10",
              "C_11^2",
              "bar C_11^2",
              "C_11^9",
              "bar C_11^9",
              "C_11^3",
              "bar C_11^3",
              "C_11^8",
              "bar C_11^8",
              "C_11^4",
              "bar C_11^4",
              "C_11^7",
              "bar C_11^7",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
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
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2"
            }
          |>
        |>,
        "id" -> "n08",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 44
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
            65
          },
          "node" -> "n09"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C11h",
        "double_symbol" -> "2C_11h",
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
                65
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C11",
              "C112",
              "C113",
              "C114",
              "C115",
              "E",
              "S11",
              "S113",
              "S115",
              "S117",
              "S119",
              "bC11",
              "bC112",
              "bC113",
              "bC114",
              "bC115",
              "bE",
              "bS11",
              "bS113",
              "bS115",
              "bS117",
              "bS119",
              "sh"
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
              65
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
              "C_11",
              "bar C_11",
              "C_11^10",
              "bar C_11^10",
              "C_11^2",
              "bar C_11^2",
              "C_11^9",
              "bar C_11^9",
              "C_11^3",
              "bar C_11^3",
              "C_11^8",
              "bar C_11^8",
              "C_11^4",
              "bar C_11^4",
              "C_11^7",
              "bar C_11^7",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
              "sigma_h",
              "bar sigma_h",
              "S_11",
              "bar S_11",
              "S_11^21",
              "bar S_11^21",
              "S_11^13",
              "bar S_11^13",
              "S_11^9",
              "bar S_11^9",
              "S_11^3",
              "bar S_11^3",
              "S_11^19",
              "bar S_11^19",
              "S_11^15",
              "bar S_11^15",
              "S_11^7",
              "bar S_11^7",
              "S_11^5",
              "bar S_11^5",
              "S_11^17",
              "bar S_11^17"
            }
          |>
        |>,
        "id" -> "n09",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 44
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2C11v",
        "double_symbol" -> "2C_11v",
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
                66,
                67,
                68,
                69,
                70,
                71,
                72,
                73,
                74,
                75,
                76,
                77,
                78,
                79,
                80,
                81,
                82,
                83,
                84,
                85,
                86,
                87
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C11", "C112", "C113", "C114", "C115", "E", "bC11", "bC112", "bC113", "bC114", "bC115", "bE", "sv"},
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
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              79,
              80,
              81,
              82,
              83,
              84,
              85,
              86,
              87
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_11",
              "bar C_11",
              "C_11^10",
              "bar C_11^10",
              "C_11^2",
              "bar C_11^2",
              "C_11^9",
              "bar C_11^9",
              "C_11^3",
              "bar C_11^3",
              "C_11^8",
              "bar C_11^8",
              "C_11^4",
              "bar C_11^4",
              "C_11^7",
              "bar C_11^7",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v"
            }
          |>
        |>,
        "id" -> "n10",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 44
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2D11h",
        "double_symbol" -> "2D_11h",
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
                71,
                72,
                73,
                74,
                75,
                76,
                77,
                78,
                79,
                80,
                81,
                82,
                83,
                84,
                85,
                86,
                87
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C11",
              "C112",
              "C113",
              "C114",
              "C115",
              "C2",
              "E",
              "S11",
              "S113",
              "S115",
              "S117",
              "S119",
              "bC11",
              "bC112",
              "bC113",
              "bC114",
              "bC115",
              "bE",
              "bS11",
              "bS113",
              "bS115",
              "bS117",
              "bS119",
              "sh",
              "sv"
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
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              79,
              80,
              81,
              82,
              83,
              84,
              85,
              86,
              87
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  (-1 Exp[2 Pi I/44] + 1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 11/44] + -1/2 Exp[2 Pi I 13/44] + 1/2 Exp[2 Pi I 15/44] + -1/2 Exp[2 Pi I 17/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 19/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  (-1/2 Exp[2 Pi I 5/44] + 1/2 Exp[2 Pi I 17/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  (-1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 15/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  (-1/2 Exp[2 Pi I 9/44] + 1/2 Exp[2 Pi I 13/44]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (1/2 + 1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 5/11] + 1/2 Exp[2 Pi I 6/11] + 1/2 Exp[2 Pi I 7/11] + 1/2 Exp[2 Pi I 8/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (1/2 Exp[2 Pi I 4/11] + 1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 3/11] + 1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/44] + -1/2 Exp[2 Pi I 3/44] + 1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 7/44] + 1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 11/44] + 1/2 Exp[2 Pi I 13/44] + -1/2 Exp[2 Pi I 15/44] + 1/2 Exp[2 Pi I 17/44] + -1/2 Exp[2 Pi I 19/44]),
                  (-1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 8/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/44] + -1/2 Exp[2 Pi I 19/44]),
                  (1/2 Exp[2 Pi I 2/11] + 1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 5/44] + -1/2 Exp[2 Pi I 17/44]),
                  (-1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 7/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/44] + -1/2 Exp[2 Pi I 15/44]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/11] + -1/2 Exp[2 Pi I 3/11] + -1/2 Exp[2 Pi I 4/11] + -1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11] + -1/2 Exp[2 Pi I 7/11] + -1/2 Exp[2 Pi I 8/11] + -1/2 Exp[2 Pi I 9/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/44] + -1/2 Exp[2 Pi I 13/44]),
                  (-1/2 Exp[2 Pi I 5/11] + -1/2 Exp[2 Pi I 6/11]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_11",
              "bar C_11",
              "C_11^10",
              "bar C_11^10",
              "C_11^2",
              "bar C_11^2",
              "C_11^9",
              "bar C_11^9",
              "C_11^3",
              "bar C_11^3",
              "C_11^8",
              "bar C_11^8",
              "C_11^4",
              "bar C_11^4",
              "C_11^7",
              "bar C_11^7",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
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
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "sigma_h",
              "bar sigma_h",
              "S_11",
              "bar S_11",
              "S_11^21",
              "bar S_11^21",
              "S_11^13",
              "bar S_11^13",
              "S_11^9",
              "bar S_11^9",
              "S_11^3",
              "bar S_11^3",
              "S_11^19",
              "bar S_11^19",
              "S_11^15",
              "bar S_11^15",
              "S_11^7",
              "bar S_11^7",
              "S_11^5",
              "bar S_11^5",
              "S_11^17",
              "bar S_11^17",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v"
            }
          |>
        |>,
        "id" -> "n11",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87
          },
          "node" -> "n11"
        |>,
        "normalizer_order" -> 88,
        "order" -> 88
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
      "level" -> "E1h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}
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
      "level" -> "E3h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1}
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
      "level" -> "E5h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1}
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
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 1, "2,1" -> 4, "2,2" -> 8, "3,1" -> 1|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E7h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 2, "1,3" -> 6, "2,1" -> 2, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 4, "2,1" -> 4, "2,2" -> 8, "3,1" -> 4|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E9h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E11h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {1, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 2, "1,3" -> 6, "2,1" -> 2, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 1, "1,2" -> 2, "1,3" -> 4, "2,1" -> 4, "2,2" -> 8, "3,1" -> 4|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E13h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1}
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
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 1, "2,1" -> 4, "2,2" -> 8, "3,1" -> 1|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 3, "1,2" -> 4, "1,3" -> 6, "2,1" -> 4, "2,2" -> 8, "3,1" -> 6|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "E15h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1}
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
      "level" -> "E17h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1}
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
      "level" -> "E19h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1}
        |>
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
      "level" -> "E21h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}
        |>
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
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2}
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
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {2, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 5}
        |>
      |>
    |>
  }
|>;
