(* 2D10d (2D_10d): data/json/2D10d.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 23,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "E",
        "centralizer_order" -> 80,
        "display" -> "E",
        "element_order" -> 1,
        "id" -> "E",
        "inverse_class" -> "E",
        "label" -> "E",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "5" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {0, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "E",
        "centralizer_order" -> 80,
        "display" -> "\\bar{E}",
        "element_order" -> 2,
        "id" -> "bE",
        "inverse_class" -> "bE",
        "label" -> "bar E",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "5" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {1, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C10",
        "centralizer_order" -> 40,
        "display" -> "2C_{10}",
        "element_order" -> 20,
        "id" -> "C10",
        "inverse_class" -> "C10",
        "label" -> "2C_10",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "C2"|>,
        "size" -> 2,
        "su2_turn" -> {1, 10}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C10",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{C}_{10}",
        "element_order" -> 20,
        "id" -> "bC10",
        "inverse_class" -> "bC10",
        "label" -> "bar 2C_10",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "C2"|>,
        "size" -> 2,
        "su2_turn" -> {11, 10}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C5",
        "centralizer_order" -> 40,
        "display" -> "2C_{5}",
        "element_order" -> 10,
        "id" -> "C5",
        "inverse_class" -> "C5",
        "label" -> "2C_5",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "bE"|>,
        "size" -> 2,
        "su2_turn" -> {1, 5}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C5",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{C}_{5}",
        "element_order" -> 5,
        "id" -> "bC5",
        "inverse_class" -> "bC5",
        "label" -> "bar 2C_5",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "E"|>,
        "size" -> 2,
        "su2_turn" -> {6, 5}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C103",
        "centralizer_order" -> 40,
        "display" -> "2C_{10}^{3}",
        "element_order" -> 20,
        "id" -> "C103",
        "inverse_class" -> "C103",
        "label" -> "2C_10^3",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "C2"|>,
        "size" -> 2,
        "su2_turn" -> {3, 10}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C103",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{C}_{10}^{3}",
        "element_order" -> 20,
        "id" -> "bC103",
        "inverse_class" -> "bC103",
        "label" -> "bar 2C_10^3",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "C2"|>,
        "size" -> 2,
        "su2_turn" -> {13, 10}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C52",
        "centralizer_order" -> 40,
        "display" -> "2C_{5}^{2}",
        "element_order" -> 5,
        "id" -> "C52",
        "inverse_class" -> "C52",
        "label" -> "2C_5^2",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "E"|>,
        "size" -> 2,
        "su2_turn" -> {2, 5}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "C52",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{C}_{5}^{2}",
        "element_order" -> 10,
        "id" -> "bC52",
        "inverse_class" -> "bC52",
        "label" -> "bar 2C_5^2",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "bE"|>,
        "size" -> 2,
        "su2_turn" -> {7, 5}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C2",
        "centralizer_order" -> 40,
        "display" -> "2C_{2}",
        "element_order" -> 4,
        "id" -> "C2",
        "inverse_class" -> "C2",
        "label" -> "2C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "C2"|>,
        "size" -> 2,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C2p",
        "centralizer_order" -> 4,
        "display" -> "20C_{2}'",
        "element_order" -> 4,
        "id" -> "C2p",
        "inverse_class" -> "C2p",
        "label" -> "20C_2'",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "C2p"|>,
        "size" -> 20,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S20",
        "centralizer_order" -> 40,
        "display" -> "2S_{20}",
        "element_order" -> 40,
        "id" -> "S20",
        "inverse_class" -> "S20",
        "label" -> "2S_20",
        "power_map" -> "bC10",
        "power_maps" -> <|"2" -> "bC10", "5" -> "S4"|>,
        "size" -> 2,
        "su2_turn" -> {31, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S20",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{S}_{20}",
        "element_order" -> 40,
        "id" -> "bS20",
        "inverse_class" -> "bS20",
        "label" -> "bar 2S_20",
        "power_map" -> "bC10",
        "power_maps" -> <|"2" -> "bC10", "5" -> "bS4"|>,
        "size" -> 2,
        "su2_turn" -> {11, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S203",
        "centralizer_order" -> 40,
        "display" -> "2S_{20}^{3}",
        "element_order" -> 40,
        "id" -> "S203",
        "inverse_class" -> "S203",
        "label" -> "2S_20^3",
        "power_map" -> "bC103",
        "power_maps" -> <|"2" -> "bC103", "5" -> "S4"|>,
        "size" -> 2,
        "su2_turn" -> {33, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S203",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{S}_{20}^{3}",
        "element_order" -> 40,
        "id" -> "bS203",
        "inverse_class" -> "bS203",
        "label" -> "bar 2S_20^3",
        "power_map" -> "bC103",
        "power_maps" -> <|"2" -> "bC103", "5" -> "bS4"|>,
        "size" -> 2,
        "su2_turn" -> {13, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S4",
        "centralizer_order" -> 40,
        "display" -> "2S_{4}",
        "element_order" -> 8,
        "id" -> "S4",
        "inverse_class" -> "S4",
        "label" -> "2S_4",
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "5" -> "bS4"|>,
        "size" -> 2,
        "su2_turn" -> {7, 4}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S4",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{S}_{4}",
        "element_order" -> 8,
        "id" -> "bS4",
        "inverse_class" -> "bS4",
        "label" -> "bar 2S_4",
        "power_map" -> "C2",
        "power_maps" -> <|"2" -> "C2", "5" -> "S4"|>,
        "size" -> 2,
        "su2_turn" -> {3, 4}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S207",
        "centralizer_order" -> 40,
        "display" -> "2S_{20}^{7}",
        "element_order" -> 40,
        "id" -> "S207",
        "inverse_class" -> "S207",
        "label" -> "2S_20^7",
        "power_map" -> "C103",
        "power_maps" -> <|"2" -> "C103", "5" -> "bS4"|>,
        "size" -> 2,
        "su2_turn" -> {37, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S207",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{S}_{20}^{7}",
        "element_order" -> 40,
        "id" -> "bS207",
        "inverse_class" -> "bS207",
        "label" -> "bar 2S_20^7",
        "power_map" -> "C103",
        "power_maps" -> <|"2" -> "C103", "5" -> "S4"|>,
        "size" -> 2,
        "su2_turn" -> {17, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S209",
        "centralizer_order" -> 40,
        "display" -> "2S_{20}^{9}",
        "element_order" -> 40,
        "id" -> "S209",
        "inverse_class" -> "S209",
        "label" -> "2S_20^9",
        "power_map" -> "C10",
        "power_maps" -> <|"2" -> "C10", "5" -> "S4"|>,
        "size" -> 2,
        "su2_turn" -> {39, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S209",
        "centralizer_order" -> 40,
        "display" -> "2\\bar{S}_{20}^{9}",
        "element_order" -> 40,
        "id" -> "bS209",
        "inverse_class" -> "bS209",
        "label" -> "bar 2S_20^9",
        "power_map" -> "C10",
        "power_maps" -> <|"2" -> "C10", "5" -> "bS4"|>,
        "size" -> 2,
        "su2_turn" -> {19, 20}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "sd",
        "centralizer_order" -> 4,
        "display" -> "20\\sigma_{d}",
        "element_order" -> 4,
        "id" -> "sd",
        "inverse_class" -> "sd",
        "label" -> "20sigma_d",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "sd"|>,
        "size" -> 20,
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
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          0,
          0,
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1/2}",
        "frobenius_schur" -> -1,
        "id" -> "E1h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_1/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            }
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
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          0,
          0,
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3/2}",
        "frobenius_schur" -> -1,
        "id" -> "E3h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_3/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            }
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
          0,
          0,
          -2,
          2,
          0,
          0,
          2,
          -2,
          0,
          0,
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{5/2}",
        "frobenius_schur" -> -1,
        "id" -> "E5h",
        "image" -> "2D_4",
        "kernel" -> "n05",
        "label" -> "E_5/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}}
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
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          0,
          0,
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{7/2}",
        "frobenius_schur" -> -1,
        "id" -> "E7h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_7/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}}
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
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          0,
          0,
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{9/2}",
        "frobenius_schur" -> -1,
        "id" -> "E9h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_9/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}}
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
        "chi" -> {
          2,
          -2,
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          0,
          0,
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{11/2}",
        "frobenius_schur" -> -1,
        "id" -> "E11h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_11/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}}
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
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          0,
          0,
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{13/2}",
        "frobenius_schur" -> -1,
        "id" -> "E13h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_13/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}}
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
          0,
          0,
          -2,
          2,
          0,
          0,
          2,
          -2,
          0,
          0,
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{15/2}",
        "frobenius_schur" -> -1,
        "id" -> "E15h",
        "image" -> "2D_4",
        "kernel" -> "n05",
        "label" -> "E_15/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}}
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
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          0,
          0,
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{17/2}",
        "frobenius_schur" -> -1,
        "id" -> "E17h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_17/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            }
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
          (2 Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-2 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I 3/20] + Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          0,
          0,
          (-1 Exp[2 Pi I 9/40] + Exp[2 Pi I 11/40]),
          (Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 11/40]),
          (-1 Exp[2 Pi I 7/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/8] + Exp[2 Pi I 3/8]),
          (Exp[2 Pi I/8] + -1 Exp[2 Pi I 3/8]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
          (-1 Exp[2 Pi I/40] + -1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
          (Exp[2 Pi I/40] + Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{19/2}",
        "frobenius_schur" -> -1,
        "id" -> "E19h",
        "image" -> "2D_20",
        "kernel" -> "n00",
        "label" -> "E_19/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {
              {Exp[2 Pi I/20], 0},
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {-1 Exp[2 Pi I/20], 0},
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              },
              {0, Exp[2 Pi I/20]}
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              },
              {0, -1 Exp[2 Pi I/20]}
            },
            {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
            {
              {Exp[2 Pi I/5], 0},
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
            },
            {
              {-1 Exp[2 Pi I/5], 0},
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
            },
            {
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
              {0, Exp[2 Pi I/5]}
            },
            {
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
              {0, -1 Exp[2 Pi I/5]}
            },
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {
              {0, -1 Exp[2 Pi I/5]},
              {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
            },
            {
              {0, Exp[2 Pi I/5]},
              {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
            },
            {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
            {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
            {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
            {
              {0, -1 Exp[2 Pi I/20]},
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/20]},
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
                0
              }
            },
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {
              {
                0,
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              },
              {-1 Exp[2 Pi I/20], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              },
              {Exp[2 Pi I/20], 0}
            },
            {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
            {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
            {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
            {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
            {
              {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
              {-1 Exp[2 Pi I/5], 0}
            },
            {
              {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
              {Exp[2 Pi I/5], 0}
            },
            {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
            {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
            {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
            {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
            {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
            {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
            {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
            {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
            {
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              },
              {0, -1 Exp[2 Pi I 3/40]}
            },
            {
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              },
              {0, Exp[2 Pi I 3/40]}
            },
            {
              {-1 Exp[2 Pi I 3/40], 0},
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              }
            },
            {
              {Exp[2 Pi I 3/40], 0},
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              }
            },
            {
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              },
              {0, -1 Exp[2 Pi I/40]}
            },
            {
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              },
              {0, Exp[2 Pi I/40]}
            },
            {
              {-1 Exp[2 Pi I/40], 0},
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              }
            },
            {
              {Exp[2 Pi I/40], 0},
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              }
            },
            {
              {
                0,
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
              },
              {Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
              },
              {-1 Exp[2 Pi I/40], 0}
            },
            {
              {
                0,
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
              },
              {Exp[2 Pi I 3/40], 0}
            },
            {
              {
                0,
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
              },
              {-1 Exp[2 Pi I 3/40], 0}
            },
            {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
            {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
            {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
            {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
            {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
            {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
            {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
            {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
            {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
            {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
            {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
            {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
            {
              {0, Exp[2 Pi I 3/40]},
              {
                (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I 3/40]},
              {
                (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                0
              }
            },
            {
              {0, Exp[2 Pi I/40]},
              {
                (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                0
              }
            },
            {
              {0, -1 Exp[2 Pi I/40]},
              {
                (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                0
              }
            }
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
      |>
    },
    "vector_irreps" -> "rotation/D10d#/character_table/irreps"
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "A1",
      "A2",
      "B1",
      "B2",
      "E1",
      "E2",
      "E3",
      "E4",
      "E5",
      "E6",
      "E7",
      "E8",
      "E9",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h",
      "E19h"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A1",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "A2",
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
        "a" -> "B1",
        "b" -> "E1h",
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
        "a" -> "B1",
        "b" -> "E3h",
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
        "a" -> "B1",
        "b" -> "E5h",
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
        "a" -> "B1",
        "b" -> "E7h",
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
        "a" -> "B1",
        "b" -> "E9h",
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
        "a" -> "B1",
        "b" -> "E11h",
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
        "a" -> "B1",
        "b" -> "E13h",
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
        "a" -> "B1",
        "b" -> "E15h",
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
        "a" -> "B1",
        "b" -> "E17h",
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
        "a" -> "B1",
        "b" -> "E19h",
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
        "a" -> "B2",
        "b" -> "E1h",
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
        "a" -> "B2",
        "b" -> "E3h",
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
        "a" -> "B2",
        "b" -> "E5h",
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
        "a" -> "B2",
        "b" -> "E7h",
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
        "a" -> "B2",
        "b" -> "E9h",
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
        "a" -> "B2",
        "b" -> "E11h",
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
        "a" -> "B2",
        "b" -> "E13h",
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
        "a" -> "B2",
        "b" -> "E15h",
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
        "a" -> "B2",
        "b" -> "E17h",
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
        "a" -> "B2",
        "b" -> "E19h",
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
        "a" -> "E1",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E1",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E1",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E1",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E1",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E1",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E1",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E1",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "E1",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "a" -> "E1",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3h",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E2",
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
        "a" -> "E3",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E3",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E3",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E3",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E3",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E3",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E3",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E3",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E3",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E4",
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
        "a" -> "E5",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E5",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E5",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E5",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E5",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E5",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E5",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E5",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E5",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E6",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E6",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E6",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E6",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E6",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E6",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E6",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E6",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E6",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E6",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E7",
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
        "a" -> "E8",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E8",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E8",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E19h",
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
        "a" -> "E8",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E17h",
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
        "a" -> "E8",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E15h",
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
        "a" -> "E8",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E13h",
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
        "a" -> "E8",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E11h",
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
        "a" -> "E8",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9h",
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
        "a" -> "E8",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7h",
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
        "a" -> "E8",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3h",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5h",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E9",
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
        "a" -> "E1h",
        "b" -> "E1h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5",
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
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "a" -> "E1h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E1h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1",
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
            "c" -> "B2",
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
            "c" -> "E1",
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
        "a" -> "E3h",
        "b" -> "E3h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E7",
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
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5",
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
        "a" -> "E3h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E6",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E3h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "a" -> "E3h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1",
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
            "c" -> "B2",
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
            "c" -> "E3",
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
        "a" -> "E3h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E5h",
        "b" -> "E5h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E5",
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
        "a" -> "E5h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E6",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3",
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
        "a" -> "E5h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E5h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1",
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
            "c" -> "B2",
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
            "c" -> "E5",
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
        "a" -> "E5h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "a" -> "E5h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E7h",
        "b" -> "E7h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E3",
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
        "a" -> "E7h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E8",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2",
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
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1",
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
            "c" -> "B2",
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
            "c" -> "E7",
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
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E7h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "a" -> "E9h",
        "b" -> "E9h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E1",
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
        "a" -> "E9h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "B1",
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
            "c" -> "B2",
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
            "c" -> "E9",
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
            "c" -> "E1",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E2",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E8",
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
        "a" -> "E9h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E4",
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
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E6",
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
        "a" -> "E11h",
        "b" -> "E11h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E1",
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
        "a" -> "E11h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E8",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E3",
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
        "a" -> "E11h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E6",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5",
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
        "a" -> "E13h",
        "b" -> "E13h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E3",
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
        "a" -> "E13h",
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E6",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E5",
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
        "a" -> "E13h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
        "b" -> "E15h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E5",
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
        "a" -> "E15h",
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E4",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 1|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1, "k" -> 2|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E7",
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
        "b" -> "E17h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E7",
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
            "c" -> "E2",
            "kappa" -> 1,
            "partners" -> {
              <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2, "k" -> 2|>}|>,
              <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>
            },
            "separation" -> "unique"
          |>,
          <|
            "N" -> 1,
            "c" -> "E9",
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
        "a" -> "E19h",
        "b" -> "E19h",
        "couplings" -> {
          <|
            "N" -> 2,
            "c" -> "A1",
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
            "c" -> "A2",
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
            "c" -> "E9",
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
    "vector_products" -> "rotation/D10d#/clebsch_gordan/products"
  |>,
  "elements" -> <|
    "count" -> 80,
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
        "class_id" -> "C10",
        "class_label" -> "2C_10",
        "euler_sign" -> 1,
        "index" -> 2,
        "inverse" -> 4,
        "matrix" -> {
          {
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
            0
          },
          {0, Exp[2 Pi I/20]}
        },
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {1, 10},
        "symbol" -> "C_10"
      |>,
      <|
        "bar" -> 1,
        "base" -> 1,
        "class_id" -> "bC10",
        "class_label" -> "bar 2C_10",
        "euler_sign" -> -1,
        "index" -> 3,
        "inverse" -> 5,
        "matrix" -> {
          {
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
            0
          },
          {0, -1 Exp[2 Pi I/20]}
        },
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {11, 10},
        "symbol" -> "bar C_10"
      |>,
      <|
        "bar" -> 0,
        "base" -> 2,
        "class_id" -> "C10",
        "class_label" -> "2C_10",
        "euler_sign" -> 1,
        "index" -> 4,
        "inverse" -> 2,
        "matrix" -> {
          {Exp[2 Pi I/20], 0},
          {
            0,
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
          }
        },
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {19, 10},
        "symbol" -> "C_10^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 2,
        "class_id" -> "bC10",
        "class_label" -> "bar 2C_10",
        "euler_sign" -> -1,
        "index" -> 5,
        "inverse" -> 3,
        "matrix" -> {
          {-1 Exp[2 Pi I/20], 0},
          {
            0,
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
          }
        },
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {9, 10},
        "symbol" -> "bar C_10^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 3,
        "class_id" -> "C5",
        "class_label" -> "2C_5",
        "euler_sign" -> 1,
        "index" -> 6,
        "inverse" -> 8,
        "matrix" -> {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {1, 5},
        "symbol" -> "C_5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 3,
        "class_id" -> "bC5",
        "class_label" -> "bar 2C_5",
        "euler_sign" -> -1,
        "index" -> 7,
        "inverse" -> 9,
        "matrix" -> {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {6, 5},
        "symbol" -> "bar C_5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 4,
        "class_id" -> "C5",
        "class_label" -> "2C_5",
        "euler_sign" -> 1,
        "index" -> 8,
        "inverse" -> 6,
        "matrix" -> {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {9, 5},
        "symbol" -> "C_5^4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 4,
        "class_id" -> "bC5",
        "class_label" -> "bar 2C_5",
        "euler_sign" -> -1,
        "index" -> 9,
        "inverse" -> 7,
        "matrix" -> {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {4, 5},
        "symbol" -> "bar C_5^4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 5,
        "class_id" -> "C103",
        "class_label" -> "2C_10^3",
        "euler_sign" -> 1,
        "index" -> 10,
        "inverse" -> 12,
        "matrix" -> {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {3, 10},
        "symbol" -> "C_10^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 5,
        "class_id" -> "bC103",
        "class_label" -> "bar 2C_10^3",
        "euler_sign" -> -1,
        "index" -> 11,
        "inverse" -> 13,
        "matrix" -> {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {13, 10},
        "symbol" -> "bar C_10^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 6,
        "class_id" -> "C103",
        "class_label" -> "2C_10^3",
        "euler_sign" -> 1,
        "index" -> 12,
        "inverse" -> 10,
        "matrix" -> {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {17, 10},
        "symbol" -> "C_10^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 6,
        "class_id" -> "bC103",
        "class_label" -> "bar 2C_10^3",
        "euler_sign" -> -1,
        "index" -> 13,
        "inverse" -> 11,
        "matrix" -> {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {7, 10},
        "symbol" -> "bar C_10^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 7,
        "class_id" -> "C52",
        "class_label" -> "2C_5^2",
        "euler_sign" -> 1,
        "index" -> 14,
        "inverse" -> 16,
        "matrix" -> {
          {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
          {0, Exp[2 Pi I/5]}
        },
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {2, 5},
        "symbol" -> "C_5^2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 7,
        "class_id" -> "bC52",
        "class_label" -> "bar 2C_5^2",
        "euler_sign" -> -1,
        "index" -> 15,
        "inverse" -> 17,
        "matrix" -> {
          {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
          {0, -1 Exp[2 Pi I/5]}
        },
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {7, 5},
        "symbol" -> "bar C_5^2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 8,
        "class_id" -> "C52",
        "class_label" -> "2C_5^2",
        "euler_sign" -> 1,
        "index" -> 16,
        "inverse" -> 14,
        "matrix" -> {
          {Exp[2 Pi I/5], 0},
          {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
        },
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {8, 5},
        "symbol" -> "C_5^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 8,
        "class_id" -> "bC52",
        "class_label" -> "bar 2C_5^2",
        "euler_sign" -> -1,
        "index" -> 17,
        "inverse" -> 15,
        "matrix" -> {
          {-1 Exp[2 Pi I/5], 0},
          {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
        },
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {3, 5},
        "symbol" -> "bar C_5^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 9,
        "class_id" -> "C2",
        "class_label" -> "2C_2",
        "euler_sign" -> 1,
        "index" -> 18,
        "inverse" -> 19,
        "matrix" -> {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 9,
        "class_id" -> "C2",
        "class_label" -> "2C_2",
        "euler_sign" -> -1,
        "index" -> 19,
        "inverse" -> 18,
        "matrix" -> {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 10,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 20,
        "inverse" -> 21,
        "matrix" -> {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 21,
        "inverse" -> 20,
        "matrix" -> {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 11,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 22,
        "inverse" -> 23,
        "matrix" -> {
          {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])},
          {-1 Exp[2 Pi I/5], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 11,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 23,
        "inverse" -> 22,
        "matrix" -> {
          {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])},
          {Exp[2 Pi I/5], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 12,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 24,
        "inverse" -> 25,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/20]}, {-1 Exp[2 Pi I 3/20], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 25,
        "inverse" -> 24,
        "matrix" -> {{0, Exp[2 Pi I 7/20]}, {Exp[2 Pi I 3/20], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 26,
        "inverse" -> 27,
        "matrix" -> {{0, -1 Exp[2 Pi I 2/5]}, {Exp[2 Pi I 3/5], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 13,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 27,
        "inverse" -> 26,
        "matrix" -> {{0, Exp[2 Pi I 2/5]}, {-1 Exp[2 Pi I 3/5], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 14,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 28,
        "inverse" -> 29,
        "matrix" -> {
          {
            0,
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
          },
          {-1 Exp[2 Pi I/20], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 14,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 29,
        "inverse" -> 28,
        "matrix" -> {
          {
            0,
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
          },
          {Exp[2 Pi I/20], 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 15,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 30,
        "inverse" -> 31,
        "matrix" -> {{0, 1}, {-1, 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 31,
        "inverse" -> 30,
        "matrix" -> {{0, -1}, {1, 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 32,
        "inverse" -> 33,
        "matrix" -> {
          {0, -1 Exp[2 Pi I/20]},
          {
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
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
        "base" -> 16,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 33,
        "inverse" -> 32,
        "matrix" -> {
          {0, Exp[2 Pi I/20]},
          {
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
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
        "base" -> 17,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 34,
        "inverse" -> 35,
        "matrix" -> {{0, Exp[2 Pi I 3/5]}, {-1 Exp[2 Pi I 2/5], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 17,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 35,
        "inverse" -> 34,
        "matrix" -> {{0, -1 Exp[2 Pi I 3/5]}, {Exp[2 Pi I 2/5], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 18,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 36,
        "inverse" -> 37,
        "matrix" -> {{0, -1 Exp[2 Pi I 3/20]}, {-1 Exp[2 Pi I 7/20], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 37,
        "inverse" -> 36,
        "matrix" -> {{0, Exp[2 Pi I 3/20]}, {Exp[2 Pi I 7/20], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> -1,
        "index" -> 38,
        "inverse" -> 39,
        "matrix" -> {
          {0, -1 Exp[2 Pi I/5]},
          {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "C2p",
        "class_label" -> "20C_2'",
        "euler_sign" -> 1,
        "index" -> 39,
        "inverse" -> 38,
        "matrix" -> {
          {0, Exp[2 Pi I/5]},
          {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0}
        },
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 20,
        "class_id" -> "S20",
        "class_label" -> "2S_20",
        "euler_sign" -> 1,
        "index" -> 40,
        "inverse" -> 42,
        "matrix" -> {{Exp[2 Pi I 9/40], 0}, {0, -1 Exp[2 Pi I 11/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {31, 20},
        "symbol" -> "S_20"
      |>,
      <|
        "bar" -> 1,
        "base" -> 20,
        "class_id" -> "bS20",
        "class_label" -> "bar 2S_20",
        "euler_sign" -> -1,
        "index" -> 41,
        "inverse" -> 43,
        "matrix" -> {{-1 Exp[2 Pi I 9/40], 0}, {0, Exp[2 Pi I 11/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {11, 20},
        "symbol" -> "bar S_20"
      |>,
      <|
        "bar" -> 0,
        "base" -> 21,
        "class_id" -> "S20",
        "class_label" -> "2S_20",
        "euler_sign" -> 1,
        "index" -> 42,
        "inverse" -> 40,
        "matrix" -> {{-1 Exp[2 Pi I 11/40], 0}, {0, Exp[2 Pi I 9/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {9, 20},
        "symbol" -> "S_20^19"
      |>,
      <|
        "bar" -> 1,
        "base" -> 21,
        "class_id" -> "bS20",
        "class_label" -> "bar 2S_20",
        "euler_sign" -> -1,
        "index" -> 43,
        "inverse" -> 41,
        "matrix" -> {{Exp[2 Pi I 11/40], 0}, {0, -1 Exp[2 Pi I 9/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {29, 20},
        "symbol" -> "bar S_20^19"
      |>,
      <|
        "bar" -> 0,
        "base" -> 22,
        "class_id" -> "S203",
        "class_label" -> "2S_20^3",
        "euler_sign" -> 1,
        "index" -> 44,
        "inverse" -> 46,
        "matrix" -> {{Exp[2 Pi I 7/40], 0}, {0, -1 Exp[2 Pi I 13/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {33, 20},
        "symbol" -> "S_20^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 22,
        "class_id" -> "bS203",
        "class_label" -> "bar 2S_20^3",
        "euler_sign" -> -1,
        "index" -> 45,
        "inverse" -> 47,
        "matrix" -> {{-1 Exp[2 Pi I 7/40], 0}, {0, Exp[2 Pi I 13/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {13, 20},
        "symbol" -> "bar S_20^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 23,
        "class_id" -> "S203",
        "class_label" -> "2S_20^3",
        "euler_sign" -> 1,
        "index" -> 46,
        "inverse" -> 44,
        "matrix" -> {{-1 Exp[2 Pi I 13/40], 0}, {0, Exp[2 Pi I 7/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {7, 20},
        "symbol" -> "S_20^17"
      |>,
      <|
        "bar" -> 1,
        "base" -> 23,
        "class_id" -> "bS203",
        "class_label" -> "bar 2S_20^3",
        "euler_sign" -> -1,
        "index" -> 47,
        "inverse" -> 45,
        "matrix" -> {{Exp[2 Pi I 13/40], 0}, {0, -1 Exp[2 Pi I 7/40]}},
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {27, 20},
        "symbol" -> "bar S_20^17"
      |>,
      <|
        "bar" -> 0,
        "base" -> 24,
        "class_id" -> "S4",
        "class_label" -> "2S_4",
        "euler_sign" -> 1,
        "index" -> 48,
        "inverse" -> 50,
        "matrix" -> {{Exp[2 Pi I/8], 0}, {0, -1 Exp[2 Pi I 3/8]}},
        "order" -> 8,
        "parity" -> -1,
        "su2_turn" -> {7, 4},
        "symbol" -> "S_4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 24,
        "class_id" -> "bS4",
        "class_label" -> "bar 2S_4",
        "euler_sign" -> -1,
        "index" -> 49,
        "inverse" -> 51,
        "matrix" -> {{-1 Exp[2 Pi I/8], 0}, {0, Exp[2 Pi I 3/8]}},
        "order" -> 8,
        "parity" -> -1,
        "su2_turn" -> {3, 4},
        "symbol" -> "bar S_4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 25,
        "class_id" -> "S4",
        "class_label" -> "2S_4",
        "euler_sign" -> 1,
        "index" -> 50,
        "inverse" -> 48,
        "matrix" -> {{-1 Exp[2 Pi I 3/8], 0}, {0, Exp[2 Pi I/8]}},
        "order" -> 8,
        "parity" -> -1,
        "su2_turn" -> {1, 4},
        "symbol" -> "S_4^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 25,
        "class_id" -> "bS4",
        "class_label" -> "bar 2S_4",
        "euler_sign" -> -1,
        "index" -> 51,
        "inverse" -> 49,
        "matrix" -> {{Exp[2 Pi I 3/8], 0}, {0, -1 Exp[2 Pi I/8]}},
        "order" -> 8,
        "parity" -> -1,
        "su2_turn" -> {5, 4},
        "symbol" -> "bar S_4^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 26,
        "class_id" -> "S207",
        "class_label" -> "2S_20^7",
        "euler_sign" -> 1,
        "index" -> 52,
        "inverse" -> 54,
        "matrix" -> {
          {Exp[2 Pi I 3/40], 0},
          {
            0,
            (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
          }
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {37, 20},
        "symbol" -> "S_20^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 26,
        "class_id" -> "bS207",
        "class_label" -> "bar 2S_20^7",
        "euler_sign" -> -1,
        "index" -> 53,
        "inverse" -> 55,
        "matrix" -> {
          {-1 Exp[2 Pi I 3/40], 0},
          {
            0,
            (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
          }
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {17, 20},
        "symbol" -> "bar S_20^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 27,
        "class_id" -> "S207",
        "class_label" -> "2S_20^7",
        "euler_sign" -> 1,
        "index" -> 54,
        "inverse" -> 52,
        "matrix" -> {
          {
            (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
            0
          },
          {0, Exp[2 Pi I 3/40]}
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {3, 20},
        "symbol" -> "S_20^13"
      |>,
      <|
        "bar" -> 1,
        "base" -> 27,
        "class_id" -> "bS207",
        "class_label" -> "bar 2S_20^7",
        "euler_sign" -> -1,
        "index" -> 55,
        "inverse" -> 53,
        "matrix" -> {
          {
            (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
            0
          },
          {0, -1 Exp[2 Pi I 3/40]}
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {23, 20},
        "symbol" -> "bar S_20^13"
      |>,
      <|
        "bar" -> 0,
        "base" -> 28,
        "class_id" -> "S209",
        "class_label" -> "2S_20^9",
        "euler_sign" -> 1,
        "index" -> 56,
        "inverse" -> 58,
        "matrix" -> {
          {Exp[2 Pi I/40], 0},
          {
            0,
            (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
          }
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {39, 20},
        "symbol" -> "S_20^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 28,
        "class_id" -> "bS209",
        "class_label" -> "bar 2S_20^9",
        "euler_sign" -> -1,
        "index" -> 57,
        "inverse" -> 59,
        "matrix" -> {
          {-1 Exp[2 Pi I/40], 0},
          {
            0,
            (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
          }
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {19, 20},
        "symbol" -> "bar S_20^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 29,
        "class_id" -> "S209",
        "class_label" -> "2S_20^9",
        "euler_sign" -> 1,
        "index" -> 58,
        "inverse" -> 56,
        "matrix" -> {
          {
            (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
            0
          },
          {0, Exp[2 Pi I/40]}
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {1, 20},
        "symbol" -> "S_20^11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 29,
        "class_id" -> "bS209",
        "class_label" -> "bar 2S_20^9",
        "euler_sign" -> -1,
        "index" -> 59,
        "inverse" -> 57,
        "matrix" -> {
          {
            (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
            0
          },
          {0, -1 Exp[2 Pi I/40]}
        },
        "order" -> 40,
        "parity" -> -1,
        "su2_turn" -> {21, 20},
        "symbol" -> "bar S_20^11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 30,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 60,
        "inverse" -> 61,
        "matrix" -> {
          {0, -1 Exp[2 Pi I/40]},
          {
            (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 30,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 61,
        "inverse" -> 60,
        "matrix" -> {
          {0, Exp[2 Pi I/40]},
          {
            (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 31,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 62,
        "inverse" -> 63,
        "matrix" -> {
          {0, -1 Exp[2 Pi I 3/40]},
          {
            (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 31,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 63,
        "inverse" -> 62,
        "matrix" -> {
          {0, Exp[2 Pi I 3/40]},
          {
            (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
            0
          }
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 32,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 64,
        "inverse" -> 65,
        "matrix" -> {{0, -1 Exp[2 Pi I/8]}, {-1 Exp[2 Pi I 3/8], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 32,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 65,
        "inverse" -> 64,
        "matrix" -> {{0, Exp[2 Pi I/8]}, {Exp[2 Pi I 3/8], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 33,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 66,
        "inverse" -> 67,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/40]}, {-1 Exp[2 Pi I 13/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 33,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 67,
        "inverse" -> 66,
        "matrix" -> {{0, Exp[2 Pi I 7/40]}, {Exp[2 Pi I 13/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 34,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 68,
        "inverse" -> 69,
        "matrix" -> {{0, -1 Exp[2 Pi I 9/40]}, {-1 Exp[2 Pi I 11/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 34,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 69,
        "inverse" -> 68,
        "matrix" -> {{0, Exp[2 Pi I 9/40]}, {Exp[2 Pi I 11/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 35,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 70,
        "inverse" -> 71,
        "matrix" -> {{0, -1 Exp[2 Pi I 11/40]}, {-1 Exp[2 Pi I 9/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 35,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 71,
        "inverse" -> 70,
        "matrix" -> {{0, Exp[2 Pi I 11/40]}, {Exp[2 Pi I 9/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 36,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 72,
        "inverse" -> 73,
        "matrix" -> {{0, -1 Exp[2 Pi I 13/40]}, {-1 Exp[2 Pi I 7/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 36,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 73,
        "inverse" -> 72,
        "matrix" -> {{0, Exp[2 Pi I 13/40]}, {Exp[2 Pi I 7/40], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 37,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 74,
        "inverse" -> 75,
        "matrix" -> {{0, -1 Exp[2 Pi I 3/8]}, {-1 Exp[2 Pi I/8], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 37,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 75,
        "inverse" -> 74,
        "matrix" -> {{0, Exp[2 Pi I 3/8]}, {Exp[2 Pi I/8], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 38,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 76,
        "inverse" -> 77,
        "matrix" -> {
          {
            0,
            (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40])
          },
          {-1 Exp[2 Pi I 3/40], 0}
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 38,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 77,
        "inverse" -> 76,
        "matrix" -> {
          {
            0,
            (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40])
          },
          {Exp[2 Pi I 3/40], 0}
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_d"
      |>,
      <|
        "bar" -> 0,
        "base" -> 39,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> 1,
        "index" -> 78,
        "inverse" -> 79,
        "matrix" -> {
          {
            0,
            (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40])
          },
          {-1 Exp[2 Pi I/40], 0}
        },
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_d"
      |>,
      <|
        "bar" -> 1,
        "base" -> 39,
        "class_id" -> "sd",
        "class_label" -> "20sigma_d",
        "euler_sign" -> -1,
        "index" -> 79,
        "inverse" -> 78,
        "matrix" -> {
          {
            0,
            (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40])
          },
          {Exp[2 Pi I/40], 0}
        },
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
        78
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
        17,
        16,
        38,
        39,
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
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        44,
        45,
        41,
        40,
        48,
        49,
        42,
        43,
        52,
        53,
        46,
        47,
        56,
        57,
        50,
        51,
        58,
        59,
        54,
        55,
        79,
        78,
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
        77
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
        16,
        17,
        39,
        38,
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
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        45,
        44,
        40,
        41,
        49,
        48,
        43,
        42,
        53,
        52,
        47,
        46,
        57,
        56,
        51,
        50,
        59,
        58,
        55,
        54,
        78,
        79,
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
        76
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
        19,
        18,
        14,
        15,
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
        20,
        21,
        43,
        42,
        46,
        47,
        40,
        41,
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
        56,
        57,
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
        61,
        60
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
        18,
        19,
        15,
        14,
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
        21,
        20,
        42,
        43,
        47,
        46,
        41,
        40,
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
        57,
        56,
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
        60,
        61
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
        17,
        16,
        8,
        9,
        13,
        12,
        36,
        37,
        38,
        39,
        20,
        21,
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
        32,
        33,
        34,
        35,
        48,
        49,
        45,
        44,
        52,
        53,
        41,
        40,
        56,
        57,
        42,
        43,
        58,
        59,
        46,
        47,
        54,
        55,
        50,
        51,
        77,
        76,
        79,
        78,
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
        75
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
        16,
        17,
        9,
        8,
        12,
        13,
        37,
        36,
        39,
        38,
        21,
        20,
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
        33,
        32,
        35,
        34,
        49,
        48,
        44,
        45,
        53,
        52,
        40,
        41,
        57,
        56,
        43,
        42,
        59,
        58,
        47,
        46,
        55,
        54,
        51,
        50,
        76,
        77,
        78,
        79,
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
        74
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
        19,
        18,
        6,
        7,
        15,
        14,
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
        33,
        32,
        35,
        34,
        36,
        37,
        38,
        39,
        20,
        21,
        22,
        23,
        47,
        46,
        50,
        51,
        43,
        42,
        54,
        55,
        40,
        41,
        58,
        59,
        44,
        45,
        56,
        57,
        48,
        49,
        52,
        53,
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
        61,
        60,
        63,
        62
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
        18,
        19,
        7,
        6,
        14,
        15,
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
        32,
        33,
        34,
        35,
        37,
        36,
        39,
        38,
        21,
        20,
        23,
        22,
        46,
        47,
        51,
        50,
        42,
        43,
        55,
        54,
        41,
        40,
        59,
        58,
        45,
        44,
        57,
        56,
        49,
        48,
        53,
        52,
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
        60,
        61,
        62,
        63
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
        17,
        16,
        0,
        1,
        13,
        12,
        4,
        5,
        9,
        8,
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21,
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
        32,
        33,
        52,
        53,
        49,
        48,
        56,
        57,
        45,
        44,
        58,
        59,
        41,
        40,
        54,
        55,
        42,
        43,
        50,
        51,
        46,
        47,
        75,
        74,
        77,
        76,
        79,
        78,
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
        73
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
        16,
        17,
        1,
        0,
        12,
        13,
        5,
        4,
        8,
        9,
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20,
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
        33,
        32,
        53,
        52,
        48,
        49,
        57,
        56,
        44,
        45,
        59,
        58,
        40,
        41,
        55,
        54,
        43,
        42,
        51,
        50,
        47,
        46,
        74,
        75,
        76,
        77,
        78,
        79,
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
        72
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
        19,
        18,
        0,
        1,
        15,
        14,
        2,
        3,
        11,
        10,
        6,
        7,
        26,
        27,
        28,
        29,
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        38,
        39,
        20,
        21,
        22,
        23,
        24,
        25,
        51,
        50,
        54,
        55,
        47,
        46,
        58,
        59,
        43,
        42,
        56,
        57,
        40,
        41,
        52,
        53,
        44,
        45,
        48,
        49,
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
        61,
        60,
        63,
        62,
        65,
        64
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
        18,
        19,
        1,
        0,
        14,
        15,
        3,
        2,
        10,
        11,
        7,
        6,
        27,
        26,
        29,
        28,
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        39,
        38,
        21,
        20,
        23,
        22,
        25,
        24,
        50,
        51,
        55,
        54,
        46,
        47,
        59,
        58,
        42,
        43,
        57,
        56,
        41,
        40,
        53,
        52,
        45,
        44,
        49,
        48,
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
        60,
        61,
        62,
        63,
        64,
        65
      },
      {
        14,
        15,
        18,
        19,
        10,
        11,
        17,
        16,
        6,
        7,
        13,
        12,
        2,
        3,
        9,
        8,
        0,
        1,
        5,
        4,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21,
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
        56,
        57,
        53,
        52,
        58,
        59,
        49,
        48,
        54,
        55,
        45,
        44,
        50,
        51,
        41,
        40,
        46,
        47,
        42,
        43,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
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
        15,
        14,
        19,
        18,
        11,
        10,
        16,
        17,
        7,
        6,
        12,
        13,
        3,
        2,
        8,
        9,
        1,
        0,
        4,
        5,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20,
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
        57,
        56,
        52,
        53,
        59,
        58,
        48,
        49,
        55,
        54,
        44,
        45,
        51,
        50,
        40,
        41,
        47,
        46,
        43,
        42,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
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
        16,
        17,
        12,
        13,
        19,
        18,
        8,
        9,
        15,
        14,
        4,
        5,
        11,
        10,
        0,
        1,
        7,
        6,
        2,
        3,
        28,
        29,
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        55,
        54,
        58,
        59,
        51,
        50,
        56,
        57,
        47,
        46,
        52,
        53,
        43,
        42,
        48,
        49,
        40,
        41,
        44,
        45,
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
        17,
        16,
        13,
        12,
        18,
        19,
        9,
        8,
        14,
        15,
        5,
        4,
        10,
        11,
        1,
        0,
        6,
        7,
        3,
        2,
        29,
        28,
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
        54,
        55,
        59,
        58,
        50,
        51,
        57,
        56,
        46,
        47,
        53,
        52,
        42,
        43,
        49,
        48,
        41,
        40,
        45,
        44,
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
        18,
        19,
        17,
        16,
        14,
        15,
        13,
        12,
        10,
        11,
        9,
        8,
        6,
        7,
        5,
        4,
        2,
        3,
        1,
        0,
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21,
        23,
        22,
        25,
        24,
        27,
        26,
        29,
        28,
        58,
        59,
        57,
        56,
        54,
        55,
        53,
        52,
        50,
        51,
        49,
        48,
        46,
        47,
        45,
        44,
        42,
        43,
        41,
        40,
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
        19,
        18,
        16,
        17,
        15,
        14,
        12,
        13,
        11,
        10,
        8,
        9,
        7,
        6,
        4,
        5,
        3,
        2,
        0,
        1,
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        59,
        58,
        56,
        57,
        55,
        54,
        52,
        53,
        51,
        50,
        48,
        49,
        47,
        46,
        44,
        45,
        43,
        42,
        40,
        41,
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
        20,
        21,
        22,
        23,
        38,
        39,
        24,
        25,
        36,
        37,
        26,
        27,
        34,
        35,
        28,
        29,
        32,
        33,
        30,
        31,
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
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        60,
        61,
        78,
        79,
        62,
        63,
        76,
        77,
        64,
        65,
        74,
        75,
        66,
        67,
        72,
        73,
        68,
        69,
        70,
        71,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42
      },
      {
        21,
        20,
        23,
        22,
        39,
        38,
        25,
        24,
        37,
        36,
        27,
        26,
        35,
        34,
        29,
        28,
        33,
        32,
        31,
        30,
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
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        61,
        60,
        79,
        78,
        63,
        62,
        77,
        76,
        65,
        64,
        75,
        74,
        67,
        66,
        73,
        72,
        69,
        68,
        71,
        70,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43
      },
      {
        22,
        23,
        24,
        25,
        20,
        21,
        26,
        27,
        38,
        39,
        28,
        29,
        36,
        37,
        30,
        31,
        34,
        35,
        33,
        32,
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
        17,
        16,
        13,
        12,
        9,
        8,
        62,
        63,
        61,
        60,
        64,
        65,
        78,
        79,
        66,
        67,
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
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46
      },
      {
        23,
        22,
        25,
        24,
        21,
        20,
        27,
        26,
        39,
        38,
        29,
        28,
        37,
        36,
        31,
        30,
        35,
        34,
        32,
        33,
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
        16,
        17,
        12,
        13,
        8,
        9,
        63,
        62,
        60,
        61,
        65,
        64,
        79,
        78,
        67,
        66,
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
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47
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
        20,
        21,
        30,
        31,
        38,
        39,
        33,
        32,
        36,
        37,
        35,
        34,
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
        17,
        16,
        13,
        12,
        64,
        65,
        63,
        62,
        66,
        67,
        61,
        60,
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
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50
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
        21,
        20,
        31,
        30,
        39,
        38,
        32,
        33,
        37,
        36,
        34,
        35,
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
        16,
        17,
        12,
        13,
        65,
        64,
        62,
        63,
        67,
        66,
        60,
        61,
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
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51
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
        33,
        32,
        20,
        21,
        35,
        34,
        38,
        39,
        37,
        36,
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
        17,
        16,
        66,
        67,
        65,
        64,
        68,
        69,
        63,
        62,
        70,
        71,
        61,
        60,
        72,
        73,
        78,
        79,
        74,
        75,
        76,
        77,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54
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
        32,
        33,
        21,
        20,
        34,
        35,
        39,
        38,
        36,
        37,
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
        16,
        17,
        67,
        66,
        64,
        65,
        69,
        68,
        62,
        63,
        71,
        70,
        60,
        61,
        73,
        72,
        79,
        78,
        75,
        74,
        77,
        76,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55
      },
      {
        28,
        29,
        30,
        31,
        26,
        27,
        33,
        32,
        24,
        25,
        35,
        34,
        22,
        23,
        37,
        36,
        20,
        21,
        39,
        38,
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
        68,
        69,
        67,
        66,
        70,
        71,
        65,
        64,
        72,
        73,
        63,
        62,
        74,
        75,
        61,
        60,
        76,
        77,
        78,
        79,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58
      },
      {
        29,
        28,
        31,
        30,
        27,
        26,
        32,
        33,
        25,
        24,
        34,
        35,
        23,
        22,
        36,
        37,
        21,
        20,
        38,
        39,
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
        69,
        68,
        66,
        67,
        71,
        70,
        64,
        65,
        73,
        72,
        62,
        63,
        75,
        74,
        60,
        61,
        77,
        76,
        79,
        78,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59
      },
      {
        30,
        31,
        33,
        32,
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
        21,
        20,
        18,
        19,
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
        70,
        71,
        69,
        68,
        72,
        73,
        67,
        66,
        74,
        75,
        65,
        64,
        76,
        77,
        63,
        62,
        78,
        79,
        61,
        60,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56
      },
      {
        31,
        30,
        32,
        33,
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
        20,
        21,
        19,
        18,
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
        71,
        70,
        68,
        69,
        73,
        72,
        66,
        67,
        75,
        74,
        64,
        65,
        77,
        76,
        62,
        63,
        79,
        78,
        60,
        61,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57
      },
      {
        32,
        33,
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
        20,
        21,
        25,
        24,
        22,
        23,
        15,
        14,
        19,
        18,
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
        73,
        72,
        70,
        71,
        75,
        74,
        68,
        69,
        77,
        76,
        66,
        67,
        79,
        78,
        64,
        65,
        60,
        61,
        62,
        63,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53
      },
      {
        33,
        32,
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
        21,
        20,
        24,
        25,
        23,
        22,
        14,
        15,
        18,
        19,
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
        72,
        73,
        71,
        70,
        74,
        75,
        69,
        68,
        76,
        77,
        67,
        66,
        78,
        79,
        65,
        64,
        61,
        60,
        63,
        62,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52
      },
      {
        34,
        35,
        36,
        37,
        32,
        33,
        38,
        39,
        31,
        30,
        20,
        21,
        29,
        28,
        22,
        23,
        27,
        26,
        24,
        25,
        11,
        10,
        15,
        14,
        19,
        18,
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
        75,
        74,
        72,
        73,
        77,
        76,
        70,
        71,
        79,
        78,
        68,
        69,
        60,
        61,
        66,
        67,
        62,
        63,
        64,
        65,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49
      },
      {
        35,
        34,
        37,
        36,
        33,
        32,
        39,
        38,
        30,
        31,
        21,
        20,
        28,
        29,
        23,
        22,
        26,
        27,
        25,
        24,
        10,
        11,
        14,
        15,
        18,
        19,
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
        74,
        75,
        73,
        72,
        76,
        77,
        71,
        70,
        78,
        79,
        69,
        68,
        61,
        60,
        67,
        66,
        63,
        62,
        65,
        64,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48
      },
      {
        36,
        37,
        38,
        39,
        34,
        35,
        20,
        21,
        32,
        33,
        22,
        23,
        31,
        30,
        24,
        25,
        29,
        28,
        26,
        27,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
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
        77,
        76,
        74,
        75,
        79,
        78,
        72,
        73,
        60,
        61,
        70,
        71,
        62,
        63,
        68,
        69,
        64,
        65,
        66,
        67,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45
      },
      {
        37,
        36,
        39,
        38,
        35,
        34,
        21,
        20,
        33,
        32,
        23,
        22,
        30,
        31,
        25,
        24,
        28,
        29,
        27,
        26,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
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
        76,
        77,
        75,
        74,
        78,
        79,
        73,
        72,
        61,
        60,
        71,
        70,
        63,
        62,
        69,
        68,
        65,
        64,
        67,
        66,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44
      },
      {
        38,
        39,
        20,
        21,
        36,
        37,
        22,
        23,
        34,
        35,
        24,
        25,
        32,
        33,
        26,
        27,
        31,
        30,
        28,
        29,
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
        79,
        78,
        76,
        77,
        60,
        61,
        74,
        75,
        62,
        63,
        72,
        73,
        64,
        65,
        70,
        71,
        66,
        67,
        68,
        69,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41
      },
      {
        39,
        38,
        21,
        20,
        37,
        36,
        23,
        22,
        35,
        34,
        25,
        24,
        33,
        32,
        27,
        26,
        30,
        31,
        29,
        28,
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
        78,
        79,
        77,
        76,
        61,
        60,
        75,
        74,
        63,
        62,
        73,
        72,
        65,
        64,
        71,
        70,
        67,
        66,
        69,
        68,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40
      },
      {
        40,
        41,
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
        56,
        57,
        55,
        54,
        58,
        59,
        78,
        79,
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
        70,
        71,
        72,
        73,
        74,
        75,
        76,
        77,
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
        19,
        18,
        16,
        17,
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
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38
      },
      {
        41,
        40,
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
        57,
        56,
        54,
        55,
        59,
        58,
        79,
        78,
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
        71,
        70,
        73,
        72,
        75,
        74,
        77,
        76,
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
        18,
        19,
        17,
        16,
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
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39
      },
      {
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
        54,
        55,
        53,
        52,
        58,
        59,
        57,
        56,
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
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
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
        14,
        15,
        18,
        19,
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
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21
      },
      {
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
        55,
        54,
        52,
        53,
        59,
        58,
        56,
        57,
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
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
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
        15,
        14,
        19,
        18,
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
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20
      },
      {
        44,
        45,
        48,
        49,
        40,
        41,
        52,
        53,
        43,
        42,
        56,
        57,
        47,
        46,
        58,
        59,
        51,
        50,
        54,
        55,
        76,
        77,
        78,
        79,
        61,
        60,
        63,
        62,
        65,
        64,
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
        19,
        18,
        8,
        9,
        16,
        17,
        12,
        13,
        38,
        39,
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
        33,
        32,
        35,
        34,
        37,
        36
      },
      {
        45,
        44,
        49,
        48,
        41,
        40,
        53,
        52,
        42,
        43,
        57,
        56,
        46,
        47,
        59,
        58,
        50,
        51,
        55,
        54,
        77,
        76,
        79,
        78,
        60,
        61,
        62,
        63,
        64,
        65,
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
        18,
        19,
        9,
        8,
        17,
        16,
        13,
        12,
        39,
        38,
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
        32,
        33,
        34,
        35,
        36,
        37
      },
      {
        46,
        47,
        42,
        43,
        50,
        51,
        41,
        40,
        54,
        55,
        45,
        44,
        58,
        59,
        49,
        48,
        56,
        57,
        53,
        52,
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
        75,
        74,
        77,
        76,
        79,
        78,
        60,
        61,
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
        18,
        19,
        10,
        11,
        14,
        15,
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
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21,
        22,
        23
      },
      {
        47,
        46,
        43,
        42,
        51,
        50,
        40,
        41,
        55,
        54,
        44,
        45,
        59,
        58,
        48,
        49,
        57,
        56,
        52,
        53,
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
        74,
        75,
        76,
        77,
        78,
        79,
        61,
        60,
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
        19,
        18,
        11,
        10,
        15,
        14,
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
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20,
        23,
        22
      },
      {
        48,
        49,
        52,
        53,
        44,
        45,
        56,
        57,
        40,
        41,
        58,
        59,
        43,
        42,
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
        61,
        60,
        63,
        62,
        65,
        64,
        66,
        67,
        68,
        69,
        70,
        71,
        72,
        73,
        11,
        10,
        6,
        7,
        15,
        14,
        2,
        3,
        19,
        18,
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
        36,
        37,
        38,
        39,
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
        33,
        32,
        35,
        34
      },
      {
        49,
        48,
        53,
        52,
        45,
        44,
        57,
        56,
        41,
        40,
        59,
        58,
        42,
        43,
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
        60,
        61,
        62,
        63,
        64,
        65,
        67,
        66,
        69,
        68,
        71,
        70,
        73,
        72,
        10,
        11,
        7,
        6,
        14,
        15,
        3,
        2,
        18,
        19,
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
        37,
        36,
        39,
        38,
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
        32,
        33,
        34,
        35
      },
      {
        50,
        51,
        46,
        47,
        54,
        55,
        42,
        43,
        58,
        59,
        41,
        40,
        56,
        57,
        45,
        44,
        52,
        53,
        49,
        48,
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
        77,
        76,
        79,
        78,
        60,
        61,
        62,
        63,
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
        27,
        26,
        29,
        28,
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        20,
        21,
        22,
        23,
        24,
        25
      },
      {
        51,
        50,
        47,
        46,
        55,
        54,
        43,
        42,
        59,
        58,
        40,
        41,
        57,
        56,
        44,
        45,
        53,
        52,
        48,
        49,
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
        76,
        77,
        78,
        79,
        61,
        60,
        63,
        62,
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
        26,
        27,
        28,
        29,
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
        21,
        20,
        23,
        22,
        25,
        24
      },
      {
        52,
        53,
        56,
        57,
        48,
        49,
        58,
        59,
        44,
        45,
        54,
        55,
        40,
        41,
        50,
        51,
        43,
        42,
        46,
        47,
        72,
        73,
        74,
        75,
        76,
        77,
        78,
        79,
        61,
        60,
        63,
        62,
        64,
        65,
        66,
        67,
        68,
        69,
        70,
        71,
        15,
        14,
        10,
        11,
        19,
        18,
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
        34,
        35,
        36,
        37,
        38,
        39,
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
        33,
        32
      },
      {
        53,
        52,
        57,
        56,
        49,
        48,
        59,
        58,
        45,
        44,
        55,
        54,
        41,
        40,
        51,
        50,
        42,
        43,
        47,
        46,
        73,
        72,
        75,
        74,
        77,
        76,
        79,
        78,
        60,
        61,
        62,
        63,
        65,
        64,
        67,
        66,
        69,
        68,
        71,
        70,
        14,
        15,
        11,
        10,
        18,
        19,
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
        35,
        34,
        37,
        36,
        39,
        38,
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
        32,
        33
      },
      {
        54,
        55,
        50,
        51,
        58,
        59,
        46,
        47,
        56,
        57,
        42,
        43,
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
        72,
        73,
        74,
        75,
        76,
        77,
        79,
        78,
        60,
        61,
        62,
        63,
        64,
        65,
        12,
        13,
        17,
        16,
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
        29,
        28,
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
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
        55,
        54,
        51,
        50,
        59,
        58,
        47,
        46,
        57,
        56,
        43,
        42,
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
        73,
        72,
        75,
        74,
        77,
        76,
        78,
        79,
        61,
        60,
        63,
        62,
        65,
        64,
        13,
        12,
        16,
        17,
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
        28,
        29,
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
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
        40,
        41,
        42,
        43,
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
        61,
        60,
        62,
        63,
        64,
        65,
        66,
        67,
        68,
        69,
        19,
        18,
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
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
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
        41,
        40,
        43,
        42,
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
        60,
        61,
        63,
        62,
        65,
        64,
        67,
        66,
        69,
        68,
        18,
        19,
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
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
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
        58,
        59,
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
        42,
        43,
        44,
        45,
        41,
        40,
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
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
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
        31,
        30,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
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
        59,
        58,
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
        43,
        42,
        45,
        44,
        40,
        41,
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
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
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
        30,
        31,
        33,
        32,
        35,
        34,
        37,
        36,
        39,
        38,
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
        60,
        61,
        62,
        63,
        79,
        78,
        64,
        65,
        77,
        76,
        66,
        67,
        75,
        74,
        68,
        69,
        73,
        72,
        70,
        71,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        23,
        22,
        20,
        21,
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
        32,
        33,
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
        61,
        60,
        63,
        62,
        78,
        79,
        65,
        64,
        76,
        77,
        67,
        66,
        74,
        75,
        69,
        68,
        72,
        73,
        71,
        70,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        22,
        23,
        21,
        20,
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
        33,
        32,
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
        62,
        63,
        64,
        65,
        60,
        61,
        66,
        67,
        79,
        78,
        68,
        69,
        77,
        76,
        70,
        71,
        75,
        74,
        72,
        73,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        25,
        24,
        22,
        23,
        27,
        26,
        20,
        21,
        29,
        28,
        38,
        39,
        31,
        30,
        36,
        37,
        32,
        33,
        34,
        35,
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
        16,
        17,
        12,
        13,
        8,
        9
      },
      {
        63,
        62,
        65,
        64,
        61,
        60,
        67,
        66,
        78,
        79,
        69,
        68,
        76,
        77,
        71,
        70,
        74,
        75,
        73,
        72,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        24,
        25,
        23,
        22,
        26,
        27,
        21,
        20,
        28,
        29,
        39,
        38,
        30,
        31,
        37,
        36,
        33,
        32,
        35,
        34,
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
        17,
        16,
        13,
        12,
        9,
        8
      },
      {
        64,
        65,
        66,
        67,
        62,
        63,
        68,
        69,
        60,
        61,
        70,
        71,
        79,
        78,
        72,
        73,
        77,
        76,
        74,
        75,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        27,
        26,
        24,
        25,
        29,
        28,
        22,
        23,
        31,
        30,
        20,
        21,
        32,
        33,
        38,
        39,
        34,
        35,
        36,
        37,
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
        16,
        17,
        12,
        13
      },
      {
        65,
        64,
        67,
        66,
        63,
        62,
        69,
        68,
        61,
        60,
        71,
        70,
        78,
        79,
        73,
        72,
        76,
        77,
        75,
        74,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        26,
        27,
        25,
        24,
        28,
        29,
        23,
        22,
        30,
        31,
        21,
        20,
        33,
        32,
        39,
        38,
        35,
        34,
        37,
        36,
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
        17,
        16,
        13,
        12
      },
      {
        66,
        67,
        68,
        69,
        64,
        65,
        70,
        71,
        62,
        63,
        72,
        73,
        60,
        61,
        74,
        75,
        79,
        78,
        76,
        77,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        29,
        28,
        26,
        27,
        31,
        30,
        24,
        25,
        32,
        33,
        22,
        23,
        34,
        35,
        20,
        21,
        36,
        37,
        38,
        39,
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
        16,
        17
      },
      {
        67,
        66,
        69,
        68,
        65,
        64,
        71,
        70,
        63,
        62,
        73,
        72,
        61,
        60,
        75,
        74,
        78,
        79,
        77,
        76,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        28,
        29,
        27,
        26,
        30,
        31,
        25,
        24,
        33,
        32,
        23,
        22,
        35,
        34,
        21,
        20,
        37,
        36,
        39,
        38,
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
        17,
        16
      },
      {
        68,
        69,
        70,
        71,
        66,
        67,
        72,
        73,
        64,
        65,
        74,
        75,
        62,
        63,
        76,
        77,
        60,
        61,
        78,
        79,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        31,
        30,
        28,
        29,
        32,
        33,
        26,
        27,
        34,
        35,
        24,
        25,
        36,
        37,
        22,
        23,
        38,
        39,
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
        69,
        68,
        71,
        70,
        67,
        66,
        73,
        72,
        65,
        64,
        75,
        74,
        63,
        62,
        77,
        76,
        61,
        60,
        79,
        78,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        30,
        31,
        29,
        28,
        33,
        32,
        27,
        26,
        35,
        34,
        25,
        24,
        37,
        36,
        23,
        22,
        39,
        38,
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
        70,
        71,
        72,
        73,
        68,
        69,
        74,
        75,
        66,
        67,
        76,
        77,
        64,
        65,
        78,
        79,
        62,
        63,
        61,
        60,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        32,
        33,
        30,
        31,
        34,
        35,
        28,
        29,
        36,
        37,
        26,
        27,
        38,
        39,
        24,
        25,
        20,
        21,
        22,
        23,
        18,
        19,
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
        71,
        70,
        73,
        72,
        69,
        68,
        75,
        74,
        67,
        66,
        77,
        76,
        65,
        64,
        79,
        78,
        63,
        62,
        60,
        61,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        33,
        32,
        31,
        30,
        35,
        34,
        29,
        28,
        37,
        36,
        27,
        26,
        39,
        38,
        25,
        24,
        21,
        20,
        23,
        22,
        19,
        18,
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
        66,
        67,
        61,
        60,
        64,
        65,
        63,
        62,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        47,
        46,
        42,
        43,
        41,
        40,
        45,
        44,
        49,
        48,
        34,
        35,
        33,
        32,
        36,
        37,
        30,
        31,
        38,
        39,
        28,
        29,
        20,
        21,
        26,
        27,
        22,
        23,
        24,
        25,
        14,
        15,
        18,
        19,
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
        67,
        66,
        60,
        61,
        65,
        64,
        62,
        63,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        46,
        47,
        43,
        42,
        40,
        41,
        44,
        45,
        48,
        49,
        35,
        34,
        32,
        33,
        37,
        36,
        31,
        30,
        39,
        38,
        29,
        28,
        21,
        20,
        27,
        26,
        23,
        22,
        25,
        24,
        15,
        14,
        19,
        18,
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
        61,
        60,
        68,
        69,
        63,
        62,
        66,
        67,
        65,
        64,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        51,
        50,
        46,
        47,
        42,
        43,
        41,
        40,
        45,
        44,
        36,
        37,
        35,
        34,
        38,
        39,
        33,
        32,
        20,
        21,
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
        10,
        11,
        14,
        15,
        18,
        19,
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
        60,
        61,
        69,
        68,
        62,
        63,
        67,
        66,
        64,
        65,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        50,
        51,
        47,
        46,
        43,
        42,
        40,
        41,
        44,
        45,
        37,
        36,
        34,
        35,
        39,
        38,
        32,
        33,
        21,
        20,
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
        11,
        10,
        15,
        14,
        19,
        18,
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
        76,
        77,
        78,
        79,
        74,
        75,
        61,
        60,
        72,
        73,
        63,
        62,
        70,
        71,
        65,
        64,
        68,
        69,
        67,
        66,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        55,
        54,
        50,
        51,
        46,
        47,
        42,
        43,
        41,
        40,
        38,
        39,
        37,
        36,
        20,
        21,
        35,
        34,
        22,
        23,
        33,
        32,
        24,
        25,
        30,
        31,
        26,
        27,
        28,
        29,
        6,
        7,
        10,
        11,
        14,
        15,
        18,
        19,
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
        77,
        76,
        79,
        78,
        75,
        74,
        60,
        61,
        73,
        72,
        62,
        63,
        71,
        70,
        64,
        65,
        69,
        68,
        66,
        67,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        54,
        55,
        51,
        50,
        47,
        46,
        43,
        42,
        40,
        41,
        39,
        38,
        36,
        37,
        21,
        20,
        34,
        35,
        23,
        22,
        32,
        33,
        25,
        24,
        31,
        30,
        27,
        26,
        29,
        28,
        7,
        6,
        11,
        10,
        15,
        14,
        19,
        18,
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
        78,
        79,
        61,
        60,
        76,
        77,
        63,
        62,
        74,
        75,
        65,
        64,
        72,
        73,
        67,
        66,
        70,
        71,
        69,
        68,
        41,
        40,
        45,
        44,
        49,
        48,
        53,
        52,
        57,
        56,
        59,
        58,
        54,
        55,
        50,
        51,
        46,
        47,
        42,
        43,
        20,
        21,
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
        33,
        32,
        28,
        29,
        30,
        31,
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
        79,
        78,
        60,
        61,
        77,
        76,
        62,
        63,
        75,
        74,
        64,
        65,
        73,
        72,
        66,
        67,
        71,
        70,
        68,
        69,
        40,
        41,
        44,
        45,
        48,
        49,
        52,
        53,
        56,
        57,
        58,
        59,
        55,
        54,
        51,
        50,
        47,
        46,
        43,
        42,
        21,
        20,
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
        32,
        33,
        29,
        28,
        31,
        30,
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
    "identity" -> "A1",
    "irreps" -> {
      "A1",
      "A2",
      "B1",
      "B2",
      "E1",
      "E2",
      "E3",
      "E4",
      "E5",
      "E6",
      "E7",
      "E8",
      "E9",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h",
      "E19h"
    },
    "kind" -> "table",
    "n_irreps" -> 23,
    "products" -> {
      <|
        "a" -> "A1",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B1",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_19/2",
        "terms" -> {<|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "B2",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_3/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E6",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E8",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_3/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_17/2 + E_19/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>, <|"irrep" -> "E19h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E1h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_9",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E9", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_2 + E_9",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_2 + E_7",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_4 + E_7",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_4 + E_5",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5 + E_6",
        "terms" -> {<|"irrep" -> "E5", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3 + E_6",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3 + E_8",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1 + E_8",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "B_1 + B_2 + E_1",
        "terms" -> {
          <|"irrep" -> "B1", "mult" -> 1|>,
          <|"irrep" -> "B2", "mult" -> 1|>,
          <|"irrep" -> "E1", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E3h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_7",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E7", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_4 + E_9",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_2 + E_5",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_6 + E_7",
        "terms" -> {<|"irrep" -> "E6", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3 + E_4",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E4", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5 + E_8",
        "terms" -> {<|"irrep" -> "E5", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1 + E_6",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "B_1 + B_2 + E_3",
        "terms" -> {
          <|"irrep" -> "B1", "mult" -> 1|>,
          <|"irrep" -> "B2", "mult" -> 1|>,
          <|"irrep" -> "E3", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_1 + E_8",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E5h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_5",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E5", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_6 + E_9",
        "terms" -> {<|"irrep" -> "E6", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_2 + E_3",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E3", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7 + E_8",
        "terms" -> {<|"irrep" -> "E7", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1 + E_4",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E4", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "B_1 + B_2 + E_5",
        "terms" -> {
          <|"irrep" -> "B1", "mult" -> 1|>,
          <|"irrep" -> "B2", "mult" -> 1|>,
          <|"irrep" -> "E5", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1 + E_6",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3 + E_8",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E7h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_3",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E3", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E3", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_8 + E_9",
        "terms" -> {<|"irrep" -> "E8", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1 + E_2",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E2", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "B_1 + B_2 + E_7",
        "terms" -> {
          <|"irrep" -> "B1", "mult" -> 1|>,
          <|"irrep" -> "B2", "mult" -> 1|>,
          <|"irrep" -> "E7", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1 + E_4",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E4", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_5 + E_8",
        "terms" -> {<|"irrep" -> "E5", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_3 + E_6",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E9h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_1",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E1", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E1", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "B_1 + B_2 + E_9",
        "terms" -> {
          <|"irrep" -> "B1", "mult" -> 1|>,
          <|"irrep" -> "B2", "mult" -> 1|>,
          <|"irrep" -> "E9", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1 + E_2",
        "terms" -> {<|"irrep" -> "E1", "mult" -> 1|>, <|"irrep" -> "E2", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7 + E_8",
        "terms" -> {<|"irrep" -> "E7", "mult" -> 1|>, <|"irrep" -> "E8", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3 + E_4",
        "terms" -> {<|"irrep" -> "E3", "mult" -> 1|>, <|"irrep" -> "E4", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_5 + E_6",
        "terms" -> {<|"irrep" -> "E5", "mult" -> 1|>, <|"irrep" -> "E6", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E11h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_1",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E1", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E1", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_8 + E_9",
        "terms" -> {<|"irrep" -> "E8", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_2 + E_3",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E3", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_6 + E_7",
        "terms" -> {<|"irrep" -> "E6", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_4 + E_5",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E13h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_3",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E3", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E3", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_6 + E_9",
        "terms" -> {<|"irrep" -> "E6", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_2 + E_5",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_4 + E_7",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E15h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_5",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E5", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E5", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_4 + E_9",
        "terms" -> {<|"irrep" -> "E4", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_2 + E_7",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E17h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_7",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E7", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E7", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E17h",
        "b" -> "E19h",
        "diagonal" -> False,
        "display" -> "E_2 + E_9",
        "terms" -> {<|"irrep" -> "E2", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19h",
        "antisymmetric" -> {<|"irrep" -> "A1", "mult" -> 1|>},
        "b" -> "E19h",
        "diagonal" -> True,
        "display" -> "{A_1} + A_2 + E_9",
        "symmetric" -> {<|"irrep" -> "A2", "mult" -> 1|>, <|"irrep" -> "E9", "mult" -> 1|>},
        "terms" -> {
          <|"irrep" -> "A1", "mult" -> 1|>,
          <|"irrep" -> "A2", "mult" -> 1|>,
          <|"irrep" -> "E9", "mult" -> 1|>
        }
      |>
    },
    "vector_products" -> "rotation/D10d#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_5 : Q_16",
    "alternative_names" -> {},
    "altmann_T" -> 49,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {"C10", "bC10", "C103", "bC103"},
        {"C5", "bC52"},
        {"bC5", "C52"},
        {"C2"},
        {"C2p", "sd"},
        {"S20", "bS20", "S203", "bS203", "S207", "bS207", "S209", "bS209"},
        {"S4", "bS4"}
      },
      "induced_class_orbits" -> {
        {"E"},
        {"bE"},
        {"C10"},
        {"bC10"},
        {"C5"},
        {"bC5"},
        {"C103"},
        {"bC103"},
        {"C52"},
        {"bC52"},
        {"C2"},
        {"C2p"},
        {"S20"},
        {"bS20"},
        {"S203"},
        {"bS203"},
        {"S4"},
        {"bS4"},
        {"S207"},
        {"bS207"},
        {"S209"},
        {"bS209"},
        {"sd"}
      },
      "induced_irrep_orbits" -> {
        {"A1"},
        {"A2"},
        {"B1"},
        {"B2"},
        {"E1"},
        {"E2"},
        {"E3"},
        {"E4"},
        {"E5"},
        {"E6"},
        {"E7"},
        {"E8"},
        {"E9"},
        {"E1h"},
        {"E3h"},
        {"E5h"},
        {"E7h"},
        {"E9h"},
        {"E11h"},
        {"E13h"},
        {"E15h"},
        {"E17h"},
        {"E19h"}
      },
      "induced_order" -> 40,
      "inner_order" -> 40,
      "irrep_orbits" -> {
        {"A1"},
        {"A2"},
        {"B1", "B2"},
        {"E1", "E3", "E7", "E9"},
        {"E2", "E6"},
        {"E4", "E8"},
        {"E5"},
        {"E1h", "E3h", "E7h", "E9h", "E11h", "E13h", "E17h", "E19h"},
        {"E5h", "E15h"}
      },
      "order" -> 640,
      "outer_order" -> 16
    |>,
    "center" -> <|
      "double_class" -> "2C1",
      "index" -> 40,
      "node" -> "n01",
      "order" -> 2,
      "symbol" -> "2C_1"
    |>,
    "centralizer" -> <|"normalizer_index" -> 40, "symbol" -> "2C_i"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "2C10",
      "index" -> 4,
      "node" -> "n11",
      "order" -> 20,
      "symbol" -> "2C_10"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/D10d#",
    "gap_smallgroup_id" -> {80, 8},
    "hermann_mauguin" -> "^d-202m",
    "hk" -> <|"H" -> "2D_20", "K" -> "2D_10"|>,
    "normalizer" -> <|"index" -> 2, "symbol" -> "2D_20h"|>,
    "order" -> 80,
    "product_form" -> <|
      "count" -> <|"direct" -> 0, "semidirect" -> 1|>,
      "decomposable" -> True,
      "direct" -> {},
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C52", "E", "bC5"},
            "class_size" -> 1,
            "double_class" -> "C5",
            "node" -> "n05",
            "order" -> 5,
            "symbol" -> "C_5"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "C2p", "E", "S4", "bE", "bS4", "sd"},
            "class_size" -> 5,
            "double_class" -> "2D2d",
            "node" -> "n10",
            "order" -> 16,
            "symbol" -> "2D_2d"
          |>,
          "symbol" -> "C_5 : 2D_2d"
        |>
      },
      "su2_subgroup" -> <|
        "double_class" -> "2D10",
        "improper_complements" -> {},
        "index" -> 2,
        "node" -> "n14",
        "symbol" -> "2D_10"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {}, "order" -> 1|>,
    "su2_subgroup" -> "2D_10",
    "symbol" -> "2D_10d",
    "symmetry_number" -> "rotation/D10d#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/D10d#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 4, "poly" -> <|"2" -> 1|>|>,
        <|"degree" -> 40, "poly" -> <|"0" -> 1, "40" -> 1|>|>,
        <|"degree" -> 42, "poly" -> <|"1" -> 1, "41" -> -1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {4, 40},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 80,
      "relation" -> <|
        "degree" -> 84,
        "terms" -> {
          <|"exponents" -> {0, 0, 2}, "value" -> 1|>,
          <|"exponents" -> {1, 2, 0}, "value" -> -1|>,
          <|"exponents" -> {21, 0, 0}, "value" -> 4|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 40, "poly" -> <|"0" -> 1, "40" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "A_2",
          "irrep_id" -> "A2"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 20, "poly" -> <|"0" -> 1, "20" -> 1|>|>,
            <|"degree" -> 22, "poly" -> <|"1" -> 1, "21" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "B_1",
          "irrep_id" -> "B1"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 20, "poly" -> <|"0" -> 1, "20" -> -1|>|>,
            <|"degree" -> 22, "poly" -> <|"1" -> 1, "21" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "B_2",
          "irrep_id" -> "B2"
        |>
      },
      "type" -> "D_22"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 8}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 8}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 40},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>
      },
      "levels" -> {}
    |>,
    "vector_pairs" -> "rotation/D10d#/invariants/vector_pairs"
  |>,
  "jj_configurations" -> <|
    "levels" -> {
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E1h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E3h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E5h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E7h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E7h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E9h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E9h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E11h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E11h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E13h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E13h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E15h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E15h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E17h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E17h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "pseudoreal",
        "members" -> {"E19h"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>,
          <|"n" -> 1, "terms" -> {<|"irrep" -> "E19h", "multiplicity" -> 1|>}|>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "A1", "multiplicity" -> 1|>}|>
        }
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2D10d.json.gz",
    "levels" -> {
      <|
        "dimension" -> 2,
        "level" -> "E1h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E9", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E3h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E7", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E5h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E5", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E7h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E3", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E9h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E1", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {1, 20},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {1, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E11h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E1", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {1, 20},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {1, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E13h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E3", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E15h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E5", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E17h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E7", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1, 0, 1}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E19h",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E9", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 1|>,
            <|"irrep" -> "A2", "multiplicity" -> 1|>,
            <|"irrep" -> "E9", "multiplicity" -> 1|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
          |>
        |>
      |>,
      <|
        "dimension" -> 4,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "A1", "multiplicity" -> 2|>,
            <|"irrep" -> "A2", "multiplicity" -> 2|>,
            <|"irrep" -> "E2", "multiplicity" -> 2|>,
            <|"irrep" -> "E7", "multiplicity" -> 1|>,
            <|"irrep" -> "E9", "multiplicity" -> 3|>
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
            "denominator" -> {2, 20},
            "numerator" -> {0, 5, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 2}
          |>,
          "polar" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {2, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 5}
          |>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/D10d#/orbifold",
  "schema" -> "point-group-atlas/double/group/1",
  "spin_orbit_levels" -> <|
    "levels" -> {
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {<|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_1",
        "orbital_id" -> "A1",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {<|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_2",
        "orbital_id" -> "A2",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {<|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "B_1",
        "orbital_id" -> "B1",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {<|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>},
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "B_2",
        "orbital_id" -> "B2",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_1",
        "orbital_id" -> "E1",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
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
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_2",
        "orbital_id" -> "E2",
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
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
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
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3",
        "orbital_id" -> "E3",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
        "terms" -> {
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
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
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4",
        "orbital_id" -> "E4",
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
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
        "terms" -> {
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
        "terms" -> {
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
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
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_5",
        "orbital_id" -> "E5",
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
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
        "terms" -> {
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
        "terms" -> {
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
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
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
        "terms" -> {
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_6",
        "orbital_id" -> "E6",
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
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
        "terms" -> {
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
        "terms" -> {
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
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
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_7",
        "orbital_id" -> "E7",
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
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "B_1", "irrep_id" -> "B1", "multiplicity" -> 1|>,
          <|"irrep" -> "B_2", "irrep_id" -> "B2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1", "irrep_id" -> "E1", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3", "irrep_id" -> "E3", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5", "irrep_id" -> "E5", "multiplicity" -> 1|>,
          <|"irrep" -> "E_6", "irrep_id" -> "E6", "multiplicity" -> 1|>,
          <|"irrep" -> "E_8", "irrep_id" -> "E8", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_8",
        "orbital_id" -> "E8",
        "terms" -> {
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "multiplicity" -> 2|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 2|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "A_1", "irrep_id" -> "A1", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2", "irrep_id" -> "A2", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2", "irrep_id" -> "E2", "multiplicity" -> 2|>,
          <|"irrep" -> "E_4", "irrep_id" -> "E4", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7", "irrep_id" -> "E7", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9", "irrep_id" -> "E9", "multiplicity" -> 2|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_9",
        "orbital_id" -> "E9",
        "terms" -> {
          <|"irrep" -> "E_1/2", "irrep_id" -> "E1h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3/2", "irrep_id" -> "E3h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>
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
            "orbital" -> "A_1",
            "orbital_id" -> "A1"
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
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "p_z", "twoMs" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "p_z", "twoMs" -> -1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "B_2",
            "orbital_id" -> "B2"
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "p_y", "twoMs" -> -1|>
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1",
            "orbital_id" -> "E1"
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
            "orbital" -> "A_1",
            "orbital_id" -> "A1"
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
            "orbital" -> "E_2",
            "orbital_id" -> "E2"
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
            "orbital" -> "E_9",
            "orbital_id" -> "E9"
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
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "f_z3", "twoMs" -> 1|>},
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {<|"c" -> Exp[2 Pi I/4], "function" -> "f_z3", "twoMs" -> -1|>},
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "B_2",
            "orbital_id" -> "B2"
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "f_yz2", "twoMs" -> -1|>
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_1",
            "orbital_id" -> "E1"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 2,
                "irrep" -> "E_13/2",
                "irrep_id" -> "E13h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> 1, "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>,
              <|
                "dim" -> 2,
                "irrep" -> "E_15/2",
                "irrep_id" -> "E15h",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> -1, "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> -1, "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_3",
            "orbital_id" -> "E3"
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> -2, "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> 2, "function" -> "f_xyz", "twoMs" -> -1|>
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
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> -2, "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>,
                  <|
                    "components" -> {
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> -2, "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 2
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "E_8",
            "orbital_id" -> "E8"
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
        <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "residues" -> {2, 12, 15, 25}|>,
        <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "residues" -> {4, 10, 17, 23}|>,
        <|"irrep" -> "E_19/2", "irrep_id" -> "E19h", "residues" -> {6, 8, 19, 21}|>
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
          "formula" -> "floor(2J/40) + floor((2J+1)/40) + 1",
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "formula" -> "floor((2J+3)/40) + floor((2J+37)/40)",
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "formula" -> "floor((2J+5)/40) + floor((2J+35)/40)",
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "formula" -> "floor((2J+7)/40) + floor((2J+33)/40)",
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "formula" -> "floor((2J+9)/40) + floor((2J+31)/40)",
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "formula" -> "floor((2J+11)/40) + floor((2J+29)/40)",
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "formula" -> "floor((2J+13)/40) + floor((2J+27)/40)",
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "formula" -> "floor((2J+15)/40) + floor((2J+25)/40)",
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "formula" -> "floor((2J+17)/40) + floor((2J+23)/40)",
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "formula" -> "floor((2J+19)/40) + floor((2J+21)/40)",
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>
      },
      "parity_label_map" -> <|
        "E_1/2" -> "E_19/2",
        "E_11/2" -> "E_9/2",
        "E_13/2" -> "E_7/2",
        "E_15/2" -> "E_5/2",
        "E_17/2" -> "E_3/2",
        "E_19/2" -> "E_1/2",
        "E_3/2" -> "E_17/2",
        "E_5/2" -> "E_15/2",
        "E_7/2" -> "E_13/2",
        "E_9/2" -> "E_11/2"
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
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> 21|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> -21|>}, "mu" -> 2|>
          }
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 40},
      "numerators" -> {
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "E_19/2",
          "irrep_id" -> "E19h"
        |>
      }
    |>,
    "integer_J" -> "rotation/D10d#/subduction_basis",
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 2,
    "count" -> 18,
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
        "normalizer_order" -> 80,
        "preimage_node" -> "n01",
        "subgroup" -> <|"double_class" -> "C1", "index" -> 80, "order" -> 1, "symbol" -> "C_1"|>,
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
          79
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
        "normalizer_order" -> 80,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 40, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/0/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 18, 19},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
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
        "normal" -> True,
        "normalizer_order" -> 80,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 20, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 20, 22, 24, 26, 28, 40, 42, 44, 46, 48, 60, 62, 64, 66, 68},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 10,
        "elements" -> {0, 1, 20, 21},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 20, 21},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 20,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 20, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "class_size" -> 10,
        "elements" -> {0, 1, 60, 61},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 60, 61},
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
              "g_index" -> 60,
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 9/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 9/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 7/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 7/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/8], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/8], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 3/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 3/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/40], "i" -> 2|>}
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
                    "terms" -> {
                      <|"e" -> 1, "i" -> 1|>,
                      <|
                        "e" -> (Exp[2 Pi I 3/40] + -1 Exp[2 Pi I 7/40] + Exp[2 Pi I 11/40] + -1 Exp[2 Pi I 15/40]),
                        "i" -> 2
                      |>
                    }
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
                    "terms" -> {
                      <|"e" -> 1, "i" -> 1|>,
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 2
                      |>
                    }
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
                    "terms" -> {
                      <|"e" -> 1, "i" -> 1|>,
                      <|
                        "e" -> (Exp[2 Pi I/40] + -1 Exp[2 Pi I 5/40] + Exp[2 Pi I 9/40] + -1 Exp[2 Pi I 13/40]),
                        "i" -> 2
                      |>
                    }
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
                    "terms" -> {
                      <|"e" -> 1, "i" -> 1|>,
                      <|
                        "e" -> (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                        "i" -> 2
                      |>
                    }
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 3/8], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 3/8], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 13/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 13/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 11/40], "i" -> 2|>}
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
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 11/40], "i" -> 2|>}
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 20, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/3/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 7, 9, 14, 16},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 7, 14, 16, 9},
          "setting" -> {
            <|
              "g_class" -> "bC5",
              "g_index" -> 7,
              "g_symbol" -> "bar C_5",
              "h_index" -> 1,
              "h_symbol" -> "C_5"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
        "preimage_node" -> "n09",
        "subgroup" -> <|"double_class" -> "C5", "index" -> 16, "order" -> 5, "symbol" -> "C_5"|>,
        "transversal" -> {0, 1, 2, 3, 20, 21, 22, 23, 40, 41, 42, 43, 60, 61, 62, 63}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 20, 21, 18, 19, 31, 30},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C2p",
                "g_index" -> 20,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2",
                "g_index" -> 18,
                "g_symbol" -> "C_2",
                "h_index" -> 4,
                "h_symbol" -> "C_2"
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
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
                      <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>
                    },
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 2,
                "irrep" -> "E19h",
                "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/4/alternative_settings/0/subduction"
          |>,
          <|
            "map" -> {0, 1, 20, 21, 30, 31, 18, 19},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C2p",
                "g_index" -> 20,
                "g_symbol" -> "C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "C2p",
                "g_index" -> 30,
                "g_symbol" -> "C_2",
                "h_index" -> 4,
                "h_symbol" -> "C_2"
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
              |>
            },
            "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/4/alternative_settings/1/subduction"
          |>
        },
        "class_size" -> 5,
        "elements" -> {0, 1, 18, 19, 20, 21, 30, 31},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 24,
          "determined" -> False,
          "distinct_subductions" -> 3,
          "map" -> {0, 1, 18, 19, 20, 21, 30, 31},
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
              "g_class" -> "C2p",
              "g_index" -> 20,
              "g_symbol" -> "C_2",
              "h_index" -> 4,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 16,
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
            "irrep" -> "E3h",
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
            "irrep" -> "E5h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D2", "index" -> 10, "order" -> 8, "symbol" -> "2D_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 40, 42, 44, 46, 48},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/4/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 18, 19, 48, 49, 50, 51},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 18, 19, 48, 49, 50, 51},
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
              "g_class" -> "S4",
              "g_index" -> 48,
              "g_symbol" -> "S_4",
              "h_index" -> 4,
              "h_symbol" -> "S_4"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
            "irrep" -> "E5h",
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
            "irrep" -> "E11h",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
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
            "irrep" -> "E13h",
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2S4", "index" -> 10, "order" -> 8, "symbol" -> "2S_4"|>,
        "transversal" -> {0, 2, 4, 6, 8, 20, 22, 24, 26, 28},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/5/subduction"
      |>,
      <|
        "class_size" -> 5,
        "elements" -> {0, 1, 18, 19, 60, 61, 70, 71},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 8,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 18, 19, 60, 61, 71, 70},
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
              "g_class" -> "sd",
              "g_index" -> 60,
              "g_symbol" -> "sigma_d",
              "h_index" -> 4,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 16,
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
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 2
                      |>
                    }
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/40], "i" -> 1|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/8], "i" -> 2|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 7/40], "i" -> 1|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/40], "i" -> 2|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/40], "i" -> 1|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 7/40], "i" -> 2|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/8], "i" -> 1|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/40], "i" -> 2|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 1
                      |>
                    }
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2v", "index" -> 10, "order" -> 8, "symbol" -> "2C_2v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 20, 22, 24, 26, 28},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/6/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 6, 7, 14, 15, 16, 17, 8, 9},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C5",
              "g_index" -> 6,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E5h",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 2|>}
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
            "irrep" -> "E7h",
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
            "irrep" -> "E13h",
            "terms" -> {
              <|"irrep" -> "1E3h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 2|>}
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C5", "index" -> 8, "order" -> 10, "symbol" -> "2C_5"|>,
        "transversal" -> {0, 2, 20, 22, 40, 42, 60, 62},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/7/subduction"
      |>,
      <|
        "class_size" -> 5,
        "elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 8,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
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
              "g_class" -> "C2p",
              "g_index" -> 20,
              "g_symbol" -> "C_2",
              "h_index" -> 4,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "S4",
              "g_index" -> 48,
              "g_symbol" -> "S_4",
              "h_index" -> 8,
              "h_symbol" -> "S_4"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 16,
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
            "irrep" -> "E5h",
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E11h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D2d", "index" -> 5, "order" -> 16, "symbol" -> "2D_2d"|>,
        "transversal" -> {0, 2, 4, 6, 8},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/8/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 16, 17, 12, 13, 8, 9, 4, 5},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C10",
              "g_index" -> 2,
              "g_symbol" -> "C_10",
              "h_index" -> 2,
              "h_symbol" -> "C_10"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C10", "index" -> 4, "order" -> 20, "symbol" -> "2C_10"|>,
        "transversal" -> {0, 20, 40, 60},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/9/subduction"
      |>,
      <|
        "class_size" -> 2,
        "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 20,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 25, 24, 28, 29, 32, 33, 37, 36},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C5",
              "g_index" -> 6,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 20,
              "g_symbol" -> "C_2",
              "h_index" -> 10,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 40,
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
                "N" -> 2,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {
              <|"irrep" -> "1E5h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5h", "multiplicity" -> 1|>
            }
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D5", "index" -> 4, "order" -> 20, "symbol" -> "2D_5"|>,
        "transversal" -> {0, 2, 40, 42},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/10/subduction"
      |>,
      <|
        "class_size" -> 2,
        "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 20,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 65, 64, 68, 69, 73, 72, 76, 77},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C5",
              "g_index" -> 6,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 60,
              "g_symbol" -> "sigma_d",
              "h_index" -> 10,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> False,
        "normalizer_order" -> 40,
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
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 2
                      |>
                    }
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
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                        "i" -> 2
                      |>
                    }
                  |>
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
                "N" -> 2,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I/8], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I/8], "i" -> 2|>}
                  |>
                },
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
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 7/40], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7h",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 9/40], "i" -> 1|>}|>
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
                "N" -> 1,
                "irrep" -> "E1h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 9/40], "i" -> 2|>}|>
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
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 7/40], "i" -> 2|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {<|"irrep" -> "E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 2,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1 Exp[2 Pi I 3/8], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {
                  <|
                    "mu" -> 1,
                    "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> Exp[2 Pi I 3/8], "i" -> 2|>}
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {
              <|"irrep" -> "1E5h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                        "i" -> 1
                      |>
                    }
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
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
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 1
                      |>
                    }
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C5v", "index" -> 4, "order" -> 20, "symbol" -> "2C_5v"|>,
        "transversal" -> {0, 2, 20, 22},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/11/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 40,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C10",
              "g_index" -> 2,
              "g_symbol" -> "C_10",
              "h_index" -> 2,
              "h_symbol" -> "C_10"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 20,
              "g_symbol" -> "C_2",
              "h_index" -> 20,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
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
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D10", "index" -> 2, "order" -> 40, "symbol" -> "2D_10"|>,
        "transversal" -> {0, 40},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/12/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
        "id" -> "n15",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 16, 17, 12, 13, 8, 9, 4, 5, 40, 41, 44, 45, 48, 49, 52, 53, 56, 57, 58, 59, 54, 55, 50, 51, 46, 47, 42, 43},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C10",
              "g_index" -> 2,
              "g_symbol" -> "C_10",
              "h_index" -> 2,
              "h_symbol" -> "C_10"
            |>,
            <|
              "g_class" -> "S20",
              "g_index" -> 40,
              "g_symbol" -> "S_20",
              "h_index" -> 20,
              "h_symbol" -> "S_20"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
                "irrep" -> "1E11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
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
                "irrep" -> "1E13h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E13h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
            "terms" -> {
              <|"irrep" -> "1E13h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E13h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E15h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E15h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
            "terms" -> {
              <|"irrep" -> "1E15h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E15h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E17h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E17h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "1E17h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E17h", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E19h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "2E19h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {
              <|"irrep" -> "1E19h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E19h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2S20", "index" -> 2, "order" -> 40, "symbol" -> "2S_20"|>,
        "transversal" -> {0, 20},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/13/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79},
        "id" -> "n16",
        "monomorphism" -> <|
          "count" -> 40,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 65, 64, 69, 68, 73, 72, 77, 76, 63, 62, 67, 66, 71, 70, 75, 74, 79, 78},
          "setting" -> {
            <|
              "g_class" -> "bE",
              "g_index" -> 1,
              "g_symbol" -> "bar E",
              "h_index" -> 1,
              "h_symbol" -> "bar E"
            |>,
            <|
              "g_class" -> "C10",
              "g_index" -> 2,
              "g_symbol" -> "C_10",
              "h_index" -> 2,
              "h_symbol" -> "C_10"
            |>,
            <|
              "g_class" -> "sd",
              "g_index" -> 60,
              "g_symbol" -> "sigma_d",
              "h_index" -> 20,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 2
                      |>
                    }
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
                "N" -> 1,
                "irrep" -> "E3h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                        "i" -> 2
                      |>
                    }
                  |>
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/8], "i" -> 2|>}|>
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 13/40], "i" -> 2|>}|>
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/40], "i" -> 2|>}|>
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
                "irrep" -> "E9h",
                "kappa" -> 1,
                "partners" -> {
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 11/40], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 13/40], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E13h",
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
                  <|"mu" -> 2, "terms" -> {<|"e" -> Exp[2 Pi I 3/8], "i" -> 1|>}|>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E15h",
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
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I/40] + Exp[2 Pi I 5/40] + -1 Exp[2 Pi I 9/40] + Exp[2 Pi I 13/40]),
                        "i" -> 1
                      |>
                    }
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E17h",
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
                  <|
                    "mu" -> 2,
                    "terms" -> {
                      <|
                        "e" -> (-1 Exp[2 Pi I 3/40] + Exp[2 Pi I 7/40] + -1 Exp[2 Pi I 11/40] + Exp[2 Pi I 15/40]),
                        "i" -> 1
                      |>
                    }
                  |>
                },
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E19h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C10v", "index" -> 2, "order" -> 40, "symbol" -> "2C_10v"|>,
        "transversal" -> {0, 20},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/14/subduction"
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
          79
        },
        "id" -> "n17",
        "monomorphism" -> <|
          "count" -> 40,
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
            79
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
              "g_class" -> "C10",
              "g_index" -> 2,
              "g_symbol" -> "C_10",
              "h_index" -> 2,
              "h_symbol" -> "C_10"
            |>,
            <|
              "g_class" -> "C2p",
              "g_index" -> 20,
              "g_symbol" -> "C_2",
              "h_index" -> 20,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "S20",
              "g_index" -> 40,
              "g_symbol" -> "S_20",
              "h_index" -> 40,
              "h_symbol" -> "S_20"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 80,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2D10d", "index" -> 1, "order" -> 80, "symbol" -> "2D_10d"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/D10d#/subduction_embeddings/embeddings/15/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 1
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2D_10d/standard"|>,
    "integer_J" -> "rotation/D10d#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "E11h" -> 2,
          "E13h" -> 2,
          "E15h" -> 2,
          "E17h" -> 2,
          "E19h" -> 2,
          "E1h" -> 2,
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
            "E1h" -> 3,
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
            "E19h" -> 1,
            "E1h" -> 0,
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
            "E19h" -> 1,
            "E1h" -> 0,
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
            "E19h" -> 3,
            "E1h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        }
      |>
    |>,
    "period" -> 20,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 17,
      "double_classes_by_order" -> <|
        "1" -> 1,
        "10" -> 1,
        "16" -> 1,
        "2" -> 1,
        "20" -> 3,
        "4" -> 2,
        "40" -> 3,
        "5" -> 1,
        "8" -> 3,
        "80" -> 1
      |>,
      "g_classes" -> 18,
      "g_classes_by_order" -> <|
        "1" -> 1,
        "10" -> 1,
        "16" -> 1,
        "2" -> 1,
        "20" -> 3,
        "4" -> 3,
        "40" -> 3,
        "5" -> 1,
        "8" -> 3,
        "80" -> 1
      |>,
      "subgroups" -> 50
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
        "index" -> 5,
        "lower" -> "n00",
        "upper" -> "n05",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 7, 9, 14, 16}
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
          "upper_elements" -> {0, 1, 18, 19}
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
          "upper_elements" -> {0, 1, 20, 21}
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
          "upper_elements" -> {0, 1, 60, 61}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n01",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar E"},
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17}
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
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 20, 21, 30, 31}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 48, 49, 50, 51}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n02",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 60, 61, 70, 71}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n02",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 2,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n06",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 20, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 20, 21, 30, 31}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n03",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 20, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 2,
        "index" -> 2,
        "lower" -> "n04",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 60, 61},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 18, 19, 60, 61, 70, 71}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n04",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 60, 61},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n09",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 7, 9, 14, 16},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_5", "bar C_5^4", "C_5^2", "C_5^3"},
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17}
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
          "lower_elements" -> {0, 1, 18, 19, 20, 21, 30, 31},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "C_2", "bar C_2", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n06",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 20, 21, 30, 31},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "C_2", "bar C_2", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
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
          "lower_elements" -> {0, 1, 18, 19, 48, 49, 50, 51},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "S_4", "bar S_4", "S_4^3", "bar S_4^3"},
          "upper_elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n07",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 48, 49, 50, 51},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "S_4", "bar S_4", "S_4^3", "bar S_4^3"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n08",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 2,
          "conjugator_symbol" -> "C_10",
          "lower_elements" -> {0, 1, 18, 19, 64, 65, 74, 75},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "sigma_d", "bar sigma_d", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n08",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 60, 61, 70, 71},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "sigma_d", "bar sigma_d", "sigma_d", "bar sigma_d"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79}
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
          "lower_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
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
          "lower_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3"
          },
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37}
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
          "lower_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3"
          },
          "upper_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n10",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "C_2",
            "bar C_2",
            "S_4",
            "bar S_4",
            "S_4^3",
            "bar S_4^3",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79
          }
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
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n11",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n11",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_2",
            "bar C_2"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 2,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n14",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37},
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
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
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
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 2,
        "index" -> 2,
        "lower" -> "n13",
        "upper" -> "n16",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77},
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
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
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
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n14",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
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
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>,
            <|
              "cartesian" -> {
                (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                0
              },
              "kind" -> "axis"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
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
            79
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n15",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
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
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_2",
            "bar C_2",
            "S_20",
            "bar S_20",
            "S_20^19",
            "bar S_20^19",
            "S_20^3",
            "bar S_20^3",
            "S_20^17",
            "bar S_20^17",
            "S_4",
            "bar S_4",
            "S_4^3",
            "bar S_4^3",
            "S_20^7",
            "bar S_20^7",
            "S_20^13",
            "bar S_20^13",
            "S_20^9",
            "bar S_20^9",
            "S_20^11",
            "bar S_20^11"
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
            79
          }
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n16",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79},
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
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                0
              },
              "kind" -> "plane_normal"
            |>
          },
          "lower_symbols" -> {
            "E",
            "bar E",
            "C_10",
            "bar C_10",
            "C_10^9",
            "bar C_10^9",
            "C_5",
            "bar C_5",
            "C_5^4",
            "bar C_5^4",
            "C_10^3",
            "bar C_10^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_2",
            "bar C_2",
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
            71,
            72,
            73,
            74,
            75,
            76,
            77,
            78,
            79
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
            79
          },
          "node" -> "n17"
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
        "index" -> 80,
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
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
            79
          },
          "node" -> "n17"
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
        "index" -> 40,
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C2",
        "double_symbol" -> "2C_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 18, 19}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bE"},
            "elements" -> {0, 1, 18, 19},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 20,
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 20, 21}, "node" -> "n03"|>,
        "class_size" -> 10,
        "double_class" -> "2C2",
        "double_symbol" -> "2C_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 20, 21}|>,
            <|"conjugator" -> 40, "conjugator_symbol" -> "S_20", "elements" -> {0, 1, 22, 23}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_10", "elements" -> {0, 1, 24, 25}|>,
            <|"conjugator" -> 44, "conjugator_symbol" -> "S_20^3", "elements" -> {0, 1, 26, 27}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_5", "elements" -> {0, 1, 28, 29}|>,
            <|"conjugator" -> 48, "conjugator_symbol" -> "S_4", "elements" -> {0, 1, 30, 31}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_5^4", "elements" -> {0, 1, 32, 33}|>,
            <|
              "conjugator" -> 46,
              "conjugator_symbol" -> "S_20^17",
              "elements" -> {0, 1, 34, 35}
            |>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_10^9", "elements" -> {0, 1, 36, 37}|>,
            <|
              "conjugator" -> 42,
              "conjugator_symbol" -> "S_20^19",
              "elements" -> {0, 1, 38, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "E", "bE"},
            "elements" -> {0, 1, 20, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 20,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 20, 21, 30, 31}, "node" -> "n06"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 60, 61}, "node" -> "n04"|>,
        "class_size" -> 10,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 60, 61}|>,
            <|"conjugator" -> 22, "conjugator_symbol" -> "C_2", "elements" -> {0, 1, 62, 63}|>,
            <|"conjugator" -> 2, "conjugator_symbol" -> "C_10", "elements" -> {0, 1, 64, 65}|>,
            <|"conjugator" -> 24, "conjugator_symbol" -> "C_2", "elements" -> {0, 1, 66, 67}|>,
            <|"conjugator" -> 6, "conjugator_symbol" -> "C_5", "elements" -> {0, 1, 68, 69}|>,
            <|"conjugator" -> 26, "conjugator_symbol" -> "C_2", "elements" -> {0, 1, 70, 71}|>,
            <|"conjugator" -> 8, "conjugator_symbol" -> "C_5^4", "elements" -> {0, 1, 72, 73}|>,
            <|"conjugator" -> 28, "conjugator_symbol" -> "C_2", "elements" -> {0, 1, 74, 75}|>,
            <|"conjugator" -> 4, "conjugator_symbol" -> "C_10^9", "elements" -> {0, 1, 76, 77}|>,
            <|"conjugator" -> 20, "conjugator_symbol" -> "C_2", "elements" -> {0, 1, 78, 79}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "sd"},
            "elements" -> {0, 1, 60, 61},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "bar E", "sigma_d", "bar sigma_d"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 20,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 60, 61, 70, 71}, "node" -> "n08"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "C5",
        "double_symbol" -> "C_5",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 7, 9, 14, 16}|>
          },
          "representative" -> <|
            "class_ids" -> {"C52", "E", "bC5"},
            "elements" -> {0, 7, 9, 14, 16},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar C_5", "bar C_5^4", "C_5^2", "C_5^3"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 16,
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 5
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 5,
        "double_class" -> "2D2",
        "double_symbol" -> "2D_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 20, 21, 30, 31}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_5^4",
              "elements" -> {0, 1, 18, 19, 22, 23, 32, 33}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_10",
              "elements" -> {0, 1, 18, 19, 24, 25, 34, 35}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_10^9",
              "elements" -> {0, 1, 18, 19, 26, 27, 36, 37}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_5",
              "elements" -> {0, 1, 18, 19, 28, 29, 38, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "E", "bE"},
            "elements" -> {0, 1, 18, 19, 20, 21, 30, 31},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "C_2", "bar C_2", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 10,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
          "node" -> "n10"
        |>,
        "normalizer_order" -> 16,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S4",
        "double_symbol" -> "2S_4",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 48, 49, 50, 51}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "S4", "bE", "bS4"},
            "elements" -> {0, 1, 18, 19, 48, 49, 50, 51},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "S_4", "bar S_4", "S_4^3", "bar S_4^3"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 10,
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 5,
        "double_class" -> "2C2v",
        "double_symbol" -> "2C_2v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 60, 61, 70, 71}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_5^4",
              "elements" -> {0, 1, 18, 19, 62, 63, 72, 73}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_10",
              "elements" -> {0, 1, 18, 19, 64, 65, 74, 75}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_10^9",
              "elements" -> {0, 1, 18, 19, 66, 67, 76, 77}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_5",
              "elements" -> {0, 1, 18, 19, 68, 69, 78, 79}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bE", "sd"},
            "elements" -> {0, 1, 18, 19, 60, 61, 70, 71},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "sigma_d", "bar sigma_d", "sigma_d", "bar sigma_d"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 10,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 18, 19, 26, 27, 36, 37, 48, 49, 50, 51, 60, 61, 70, 71},
          "node" -> "n10"
        |>,
        "normalizer_order" -> 16,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C5",
        "double_symbol" -> "2C_5",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C5", "C52", "E", "bC5", "bC52", "bE"},
            "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3"
            }
          |>
        |>,
        "id" -> "n09",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 10
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 5,
        "double_class" -> "2D2d",
        "double_symbol" -> "2D_2d",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_5^4",
              "elements" -> {0, 1, 18, 19, 22, 23, 32, 33, 48, 49, 50, 51, 66, 67, 76, 77}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_10",
              "elements" -> {0, 1, 18, 19, 24, 25, 34, 35, 48, 49, 50, 51, 68, 69, 78, 79}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_10^9",
              "elements" -> {0, 1, 18, 19, 26, 27, 36, 37, 48, 49, 50, 51, 60, 61, 70, 71}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_5",
              "elements" -> {0, 1, 18, 19, 28, 29, 38, 39, 48, 49, 50, 51, 62, 63, 72, 73}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C2p", "E", "S4", "bE", "bS4", "sd"},
            "elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "C_2",
              "bar C_2",
              "S_4",
              "bar S_4",
              "S_4^3",
              "bar S_4^3",
              "sigma_d",
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n10",
        "index" -> 5,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 18, 19, 20, 21, 30, 31, 48, 49, 50, 51, 64, 65, 74, 75},
          "node" -> "n10"
        |>,
        "normalizer_order" -> 16,
        "order" -> 16
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C10",
        "double_symbol" -> "2C_10",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C10", "C103", "C2", "C5", "C52", "E", "bC10", "bC103", "bC5", "bC52", "bE"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_10",
              "bar C_10",
              "C_10^9",
              "bar C_10^9",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_10^3",
              "bar C_10^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_2",
              "bar C_2"
            }
          |>
        |>,
        "id" -> "n11",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 2,
        "double_class" -> "2D5",
        "double_symbol" -> "2D_5",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37}
            |>,
            <|
              "conjugator" -> 40,
              "conjugator_symbol" -> "S_20",
              "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2p", "C5", "C52", "E", "bC5", "bC52", "bE"},
            "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37},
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
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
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
        "id" -> "n12",
        "index" -> 4,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n14"
        |>,
        "normalizer_order" -> 40,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 2,
        "double_class" -> "2C5v",
        "double_symbol" -> "2C_5v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77}
            |>,
            <|
              "conjugator" -> 20,
              "conjugator_symbol" -> "C_2",
              "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 62, 63, 66, 67, 70, 71, 74, 75, 78, 79}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C5", "C52", "E", "bC5", "bC52", "bE", "sd"},
            "elements" -> {0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 60, 61, 64, 65, 68, 69, 72, 73, 76, 77},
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
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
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
        "id" -> "n13",
        "index" -> 4,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79},
          "node" -> "n16"
        |>,
        "normalizer_order" -> 40,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2D10",
        "double_symbol" -> "2D_10",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C10", "C103", "C2", "C2p", "C5", "C52", "E", "bC10", "bC103", "bC5", "bC52", "bE"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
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
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_10",
              "bar C_10",
              "C_10^9",
              "bar C_10^9",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_10^3",
              "bar C_10^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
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
        "id" -> "n14",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 40
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S20",
        "double_symbol" -> "2S_20",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59}
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C10",
              "C103",
              "C2",
              "C5",
              "C52",
              "E",
              "S20",
              "S203",
              "S207",
              "S209",
              "S4",
              "bC10",
              "bC103",
              "bC5",
              "bC52",
              "bE",
              "bS20",
              "bS203",
              "bS207",
              "bS209",
              "bS4"
            },
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59},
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
              "C_10",
              "bar C_10",
              "C_10^9",
              "bar C_10^9",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_10^3",
              "bar C_10^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_2",
              "bar C_2",
              "S_20",
              "bar S_20",
              "S_20^19",
              "bar S_20^19",
              "S_20^3",
              "bar S_20^3",
              "S_20^17",
              "bar S_20^17",
              "S_4",
              "bar S_4",
              "S_4^3",
              "bar S_4^3",
              "S_20^7",
              "bar S_20^7",
              "S_20^13",
              "bar S_20^13",
              "S_20^9",
              "bar S_20^9",
              "S_20^11",
              "bar S_20^11"
            }
          |>
        |>,
        "id" -> "n15",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 40
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2C10v",
        "double_symbol" -> "2C_10v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C10", "C103", "C2", "C5", "C52", "E", "bC10", "bC103", "bC5", "bC52", "bE", "sd"},
            "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79},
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
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_10",
              "bar C_10",
              "C_10^9",
              "bar C_10^9",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_10^3",
              "bar C_10^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_2",
              "bar C_2",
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
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n16",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 40
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2D10d",
        "double_symbol" -> "2D_10d",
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
                79
              }
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C10",
              "C103",
              "C2",
              "C2p",
              "C5",
              "C52",
              "E",
              "S20",
              "S203",
              "S207",
              "S209",
              "S4",
              "bC10",
              "bC103",
              "bC5",
              "bC52",
              "bE",
              "bS20",
              "bS203",
              "bS207",
              "bS209",
              "bS4",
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
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {1, 0, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "axis"|>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 + -1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1 Exp[2 Pi I/20] + 1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 5/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 3/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (-1/2 Exp[2 Pi I 2/5] + -1/2 Exp[2 Pi I 3/5]),
                  (-1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 7/20]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
              <|
                "cartesian" -> {
                  (Exp[2 Pi I/20] + -1/2 Exp[2 Pi I 3/20] + 1/2 Exp[2 Pi I 5/20] + -1/2 Exp[2 Pi I 7/20]),
                  (1/2 + 1/2 Exp[2 Pi I 2/5] + 1/2 Exp[2 Pi I 3/5]),
                  0
                },
                "kind" -> "axis"
              |>,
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
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 11/40] + 1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I/40] + -1/2 Exp[2 Pi I 3/40] + 1/2 Exp[2 Pi I 5/40] + -1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (-1/2 Exp[2 Pi I/8] + 1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (-1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (-1/2 Exp[2 Pi I 9/40] + 1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  (1/2 Exp[2 Pi I/8] + -1/2 Exp[2 Pi I 3/8]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/40] + -1/2 Exp[2 Pi I 13/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 5/40] + 1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 13/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 9/40] + -1/2 Exp[2 Pi I 11/40]),
                  (1/2 Exp[2 Pi I/40] + 1/2 Exp[2 Pi I 3/40] + -1/2 Exp[2 Pi I 7/40] + 1/2 Exp[2 Pi I 11/40] + -1/2 Exp[2 Pi I 15/40]),
                  0
                },
                "kind" -> "plane_normal"
              |>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_10",
              "bar C_10",
              "C_10^9",
              "bar C_10^9",
              "C_5",
              "bar C_5",
              "C_5^4",
              "bar C_5^4",
              "C_10^3",
              "bar C_10^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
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
              "S_20",
              "bar S_20",
              "S_20^19",
              "bar S_20^19",
              "S_20^3",
              "bar S_20^3",
              "S_20^17",
              "bar S_20^17",
              "S_4",
              "bar S_4",
              "S_4^3",
              "bar S_4^3",
              "S_20^7",
              "bar S_20^7",
              "S_20^13",
              "bar S_20^13",
              "S_20^9",
              "bar S_20^9",
              "S_20^11",
              "bar S_20^11",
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
              "bar sigma_d",
              "sigma_d",
              "bar sigma_d"
            }
          |>
        |>,
        "id" -> "n17",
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
            79
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 80,
        "order" -> 80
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
          "denominator" -> {1, 1, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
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
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1, 0, 1}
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
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 0, 1}
        |>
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
      "level" -> "E7h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 0, 0, 1}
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
          "counts" -> <|"1,1" -> 2, "1,2" -> 4, "1,3" -> 5, "2,1" -> 4, "2,2" -> 8, "3,1" -> 5|>,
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
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1}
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
          "counts" -> <|"1,1" -> 2, "1,2" -> 4, "1,3" -> 5, "2,1" -> 4, "2,2" -> 8, "3,1" -> 5|>,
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
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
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
      "level" -> "E13h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 0, 0, 1}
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
      "level" -> "E15h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 0, 1}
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
      "level" -> "E17h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 20},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1, 0, 1}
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
      "level" -> "E19h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 1, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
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
          "denominator" -> {1, 1, 20},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2}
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
          "denominator" -> {1, 1, 20},
          "numerator" -> {2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 20},
          "numerator" -> {2, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 5}
        |>
      |>
    |>
  }
|>;
