(* 2C10h (2C_10h): data/json/2C10h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 40,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "E",
        "centralizer_order" -> 40,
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
        "centralizer_order" -> 40,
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
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C10",
        "centralizer_order" -> 40,
        "display" -> "C_{10}",
        "element_order" -> 20,
        "id" -> "C10",
        "inverse_class" -> "C109",
        "label" -> "C_10",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "C2"|>,
        "size" -> 1,
        "su2_turn" -> {1, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C10",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{10}",
        "element_order" -> 20,
        "id" -> "bC10",
        "inverse_class" -> "bC109",
        "label" -> "bar C_10",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "bC2"|>,
        "size" -> 1,
        "su2_turn" -> {11, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C5",
        "centralizer_order" -> 40,
        "display" -> "C_{5}",
        "element_order" -> 10,
        "id" -> "C5",
        "inverse_class" -> "C54",
        "label" -> "C_5",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {1, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C5",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{5}",
        "element_order" -> 5,
        "id" -> "bC5",
        "inverse_class" -> "bC54",
        "label" -> "bar C_5",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {6, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C103",
        "centralizer_order" -> 40,
        "display" -> "C_{10}^{3}",
        "element_order" -> 20,
        "id" -> "C103",
        "inverse_class" -> "C107",
        "label" -> "C_10^3",
        "power_map" -> "bC53",
        "power_maps" -> <|"2" -> "bC53", "5" -> "bC2"|>,
        "size" -> 1,
        "su2_turn" -> {3, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C103",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{10}^{3}",
        "element_order" -> 20,
        "id" -> "bC103",
        "inverse_class" -> "bC107",
        "label" -> "bar C_10^3",
        "power_map" -> "bC53",
        "power_maps" -> <|"2" -> "bC53", "5" -> "C2"|>,
        "size" -> 1,
        "su2_turn" -> {13, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C52",
        "centralizer_order" -> 40,
        "display" -> "C_{5}^{2}",
        "element_order" -> 5,
        "id" -> "C52",
        "inverse_class" -> "C53",
        "label" -> "C_5^2",
        "power_map" -> "bC54",
        "power_maps" -> <|"2" -> "bC54", "5" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {2, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C52",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{5}^{2}",
        "element_order" -> 10,
        "id" -> "bC52",
        "inverse_class" -> "bC53",
        "label" -> "bar C_5^2",
        "power_map" -> "bC54",
        "power_maps" -> <|"2" -> "bC54", "5" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {7, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C2",
        "centralizer_order" -> 40,
        "display" -> "C_{2}",
        "element_order" -> 4,
        "id" -> "C2",
        "inverse_class" -> "bC2",
        "label" -> "C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "C2"|>,
        "size" -> 1,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C2",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{2}",
        "element_order" -> 4,
        "id" -> "bC2",
        "inverse_class" -> "C2",
        "label" -> "bar C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "bC2"|>,
        "size" -> 1,
        "su2_turn" -> {3, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C53",
        "centralizer_order" -> 40,
        "display" -> "C_{5}^{3}",
        "element_order" -> 5,
        "id" -> "C53",
        "inverse_class" -> "C52",
        "label" -> "C_5^3",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {8, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C53",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{5}^{3}",
        "element_order" -> 10,
        "id" -> "bC53",
        "inverse_class" -> "bC52",
        "label" -> "bar C_5^3",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {3, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C107",
        "centralizer_order" -> 40,
        "display" -> "C_{10}^{7}",
        "element_order" -> 20,
        "id" -> "C107",
        "inverse_class" -> "C103",
        "label" -> "C_10^7",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "C2"|>,
        "size" -> 1,
        "su2_turn" -> {17, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C107",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{10}^{7}",
        "element_order" -> 20,
        "id" -> "bC107",
        "inverse_class" -> "bC103",
        "label" -> "bar C_10^7",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "bC2"|>,
        "size" -> 1,
        "su2_turn" -> {7, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C54",
        "centralizer_order" -> 40,
        "display" -> "C_{5}^{4}",
        "element_order" -> 10,
        "id" -> "C54",
        "inverse_class" -> "C5",
        "label" -> "C_5^4",
        "power_map" -> "C53",
        "power_maps" -> <|"2" -> "C53", "5" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {9, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C54",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{5}^{4}",
        "element_order" -> 5,
        "id" -> "bC54",
        "inverse_class" -> "bC5",
        "label" -> "bar C_5^4",
        "power_map" -> "C53",
        "power_maps" -> <|"2" -> "C53", "5" -> "E"|>,
        "size" -> 1,
        "su2_turn" -> {4, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C109",
        "centralizer_order" -> 40,
        "display" -> "C_{10}^{9}",
        "element_order" -> 20,
        "id" -> "C109",
        "inverse_class" -> "C10",
        "label" -> "C_10^9",
        "power_map" -> "C54",
        "power_maps" -> <|"2" -> "C54", "5" -> "bC2"|>,
        "size" -> 1,
        "su2_turn" -> {19, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C109",
        "centralizer_order" -> 40,
        "display" -> "\\bar{C}_{10}^{9}",
        "element_order" -> 20,
        "id" -> "bC109",
        "inverse_class" -> "bC10",
        "label" -> "bar C_10^9",
        "power_map" -> "C54",
        "power_maps" -> <|"2" -> "C54", "5" -> "C2"|>,
        "size" -> 1,
        "su2_turn" -> {9, 10}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "i",
        "centralizer_order" -> 40,
        "display" -> "i",
        "element_order" -> 2,
        "id" -> "i",
        "inverse_class" -> "i",
        "label" -> "i",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "5" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {0, 1}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "i",
        "centralizer_order" -> 40,
        "display" -> "\\bar{i}",
        "element_order" -> 2,
        "id" -> "bi",
        "inverse_class" -> "bi",
        "label" -> "bar i",
        "power_map" -> "E",
        "power_maps" -> <|"2" -> "E", "5" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {1, 1}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "sh",
        "centralizer_order" -> 40,
        "display" -> "\\sigma_{h}",
        "element_order" -> 4,
        "id" -> "sh",
        "inverse_class" -> "bsh",
        "label" -> "sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "sh"|>,
        "size" -> 1,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "sh",
        "centralizer_order" -> 40,
        "display" -> "\\bar{\\sigma}_{h}",
        "element_order" -> 4,
        "id" -> "bsh",
        "inverse_class" -> "sh",
        "label" -> "bar sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "5" -> "bsh"|>,
        "size" -> 1,
        "su2_turn" -> {3, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S10",
        "centralizer_order" -> 40,
        "display" -> "S_{10}",
        "element_order" -> 10,
        "id" -> "S10",
        "inverse_class" -> "S109",
        "label" -> "S_10",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {8, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S10",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{10}",
        "element_order" -> 10,
        "id" -> "bS10",
        "inverse_class" -> "bS109",
        "label" -> "bar S_10",
        "power_map" -> "bC5",
        "power_maps" -> <|"2" -> "bC5", "5" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {3, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S5",
        "centralizer_order" -> 40,
        "display" -> "S_{5}",
        "element_order" -> 20,
        "id" -> "S5",
        "inverse_class" -> "S59",
        "label" -> "S_5",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "sh"|>,
        "size" -> 1,
        "su2_turn" -> {17, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S5",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{5}",
        "element_order" -> 20,
        "id" -> "bS5",
        "inverse_class" -> "bS59",
        "label" -> "bar S_5",
        "power_map" -> "bC52",
        "power_maps" -> <|"2" -> "bC52", "5" -> "bsh"|>,
        "size" -> 1,
        "su2_turn" -> {7, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S103",
        "centralizer_order" -> 40,
        "display" -> "S_{10}^{3}",
        "element_order" -> 10,
        "id" -> "S103",
        "inverse_class" -> "S107",
        "label" -> "S_10^3",
        "power_map" -> "C53",
        "power_maps" -> <|"2" -> "C53", "5" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {9, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S103",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{10}^{3}",
        "element_order" -> 10,
        "id" -> "bS103",
        "inverse_class" -> "bS107",
        "label" -> "bar S_10^3",
        "power_map" -> "C53",
        "power_maps" -> <|"2" -> "C53", "5" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {4, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S57",
        "centralizer_order" -> 40,
        "display" -> "S_{5}^{7}",
        "element_order" -> 20,
        "id" -> "S57",
        "inverse_class" -> "S53",
        "label" -> "S_5^7",
        "power_map" -> "C54",
        "power_maps" -> <|"2" -> "C54", "5" -> "bsh"|>,
        "size" -> 1,
        "su2_turn" -> {19, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S57",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{5}^{7}",
        "element_order" -> 20,
        "id" -> "bS57",
        "inverse_class" -> "bS53",
        "label" -> "bar S_5^7",
        "power_map" -> "C54",
        "power_maps" -> <|"2" -> "C54", "5" -> "sh"|>,
        "size" -> 1,
        "su2_turn" -> {9, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S53",
        "centralizer_order" -> 40,
        "display" -> "S_{5}^{3}",
        "element_order" -> 20,
        "id" -> "S53",
        "inverse_class" -> "S57",
        "label" -> "S_5^3",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "sh"|>,
        "size" -> 1,
        "su2_turn" -> {1, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S53",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{5}^{3}",
        "element_order" -> 20,
        "id" -> "bS53",
        "inverse_class" -> "bS57",
        "label" -> "bar S_5^3",
        "power_map" -> "C5",
        "power_maps" -> <|"2" -> "C5", "5" -> "bsh"|>,
        "size" -> 1,
        "su2_turn" -> {11, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S107",
        "centralizer_order" -> 40,
        "display" -> "S_{10}^{7}",
        "element_order" -> 10,
        "id" -> "S107",
        "inverse_class" -> "S103",
        "label" -> "S_10^7",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {1, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S107",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{10}^{7}",
        "element_order" -> 10,
        "id" -> "bS107",
        "inverse_class" -> "bS103",
        "label" -> "bar S_10^7",
        "power_map" -> "C52",
        "power_maps" -> <|"2" -> "C52", "5" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {6, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S59",
        "centralizer_order" -> 40,
        "display" -> "S_{5}^{9}",
        "element_order" -> 20,
        "id" -> "S59",
        "inverse_class" -> "S5",
        "label" -> "S_5^9",
        "power_map" -> "bC53",
        "power_maps" -> <|"2" -> "bC53", "5" -> "bsh"|>,
        "size" -> 1,
        "su2_turn" -> {3, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S59",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{5}^{9}",
        "element_order" -> 20,
        "id" -> "bS59",
        "inverse_class" -> "bS5",
        "label" -> "bar S_5^9",
        "power_map" -> "bC53",
        "power_maps" -> <|"2" -> "bC53", "5" -> "sh"|>,
        "size" -> 1,
        "su2_turn" -> {13, 10}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S109",
        "centralizer_order" -> 40,
        "display" -> "S_{10}^{9}",
        "element_order" -> 10,
        "id" -> "S109",
        "inverse_class" -> "S10",
        "label" -> "S_10^9",
        "power_map" -> "bC54",
        "power_maps" -> <|"2" -> "bC54", "5" -> "i"|>,
        "size" -> 1,
        "su2_turn" -> {2, 5}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S109",
        "centralizer_order" -> 40,
        "display" -> "\\bar{S}_{10}^{9}",
        "element_order" -> 10,
        "id" -> "bS109",
        "inverse_class" -> "bS10",
        "label" -> "bar S_10^9",
        "power_map" -> "bC54",
        "power_maps" -> <|"2" -> "bC54", "5" -> "bi"|>,
        "size" -> 1,
        "su2_turn" -> {7, 5}
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5]
        },
        "conjugate_of" -> "2E1hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{1/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E1hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "1E_1/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_1/2,g",
        "pair_label" -> "1E_1/2,g 2E_1/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])
        },
        "conjugate_of" -> "1E1hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{1/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E1hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "2E_1/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_1/2,g",
        "pair_label" -> "1E_1/2,g 2E_1/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5]
        },
        "conjugate_of" -> "2E3hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{3/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E3hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "1E_3/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_3/2,g",
        "pair_label" -> "1E_3/2,g 2E_3/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5]
        },
        "conjugate_of" -> "1E3hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{3/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E3hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "2E_3/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_3/2,g",
        "pair_label" -> "1E_3/2,g 2E_3/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1
        },
        "conjugate_of" -> "2E5hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{5/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E5hg",
        "image" -> "C_4",
        "kernel" -> "n10",
        "label" -> "1E_5/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_5/2,g",
        "pair_label" -> "1E_5/2,g 2E_5/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1
        },
        "conjugate_of" -> "1E5hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{5/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E5hg",
        "image" -> "C_4",
        "kernel" -> "n10",
        "label" -> "2E_5/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_5/2,g",
        "pair_label" -> "1E_5/2,g 2E_5/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5]
        },
        "conjugate_of" -> "2E7hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{7/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E7hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "1E_7/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_7/2,g",
        "pair_label" -> "1E_7/2,g 2E_7/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5]
        },
        "conjugate_of" -> "1E7hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{7/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E7hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "2E_7/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_7/2,g",
        "pair_label" -> "1E_7/2,g 2E_7/2,g",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])
        },
        "conjugate_of" -> "2E9hg",
        "dim" -> 1,
        "display" -> "{}^{1}E_{9/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "1E9hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "1E_9/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}}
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
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5]
        },
        "conjugate_of" -> "1E9hg",
        "dim" -> 1,
        "display" -> "{}^{2}E_{9/2,g}",
        "frobenius_schur" -> 0,
        "id" -> "2E9hg",
        "image" -> "C_20",
        "kernel" -> "n02",
        "label" -> "2E_9/2,g",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}}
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
          1,
          -1,
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5]
        },
        "conjugate_of" -> "2E1hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{1/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E1hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "1E_1/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_1/2,u",
        "pair_label" -> "1E_1/2,u 2E_1/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])
        },
        "conjugate_of" -> "1E1hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{1/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E1hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "2E_1/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_1/2,u",
        "pair_label" -> "1E_1/2,u 2E_1/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5]
        },
        "conjugate_of" -> "2E3hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{3/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E3hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "1E_3/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_3/2,u",
        "pair_label" -> "1E_3/2,u 2E_3/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5]
        },
        "conjugate_of" -> "1E3hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{3/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E3hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "2E_3/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_3/2,u",
        "pair_label" -> "1E_3/2,u 2E_3/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1
        },
        "conjugate_of" -> "2E5hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{5/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E5hu",
        "image" -> "C_4",
        "kernel" -> "n11",
        "label" -> "1E_5/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_5/2,u",
        "pair_label" -> "1E_5/2,u 2E_5/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          1,
          -1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1,
          1
        },
        "conjugate_of" -> "1E5hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{5/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E5hu",
        "image" -> "C_4",
        "kernel" -> "n11",
        "label" -> "2E_5/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1}},
            {{1}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_5/2,u",
        "pair_label" -> "1E_5/2,u 2E_5/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5]
        },
        "conjugate_of" -> "2E7hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{7/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E7hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "1E_7/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "1E_7/2,u",
        "pair_label" -> "1E_7/2,u 2E_7/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5]
        },
        "conjugate_of" -> "1E7hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{7/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E7hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "2E_7/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "2E_7/2,u",
        "pair_label" -> "1E_7/2,u 2E_7/2,u",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])
        },
        "conjugate_of" -> "2E9hu",
        "dim" -> 1,
        "display" -> "{}^{1}E_{9/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "1E9hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "1E_9/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}}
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
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/20],
          Exp[2 Pi I 3/20],
          Exp[2 Pi I/5],
          -1 Exp[2 Pi I/5],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 7/20],
          -1 Exp[2 Pi I 2/5],
          Exp[2 Pi I 2/5],
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]),
          (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]),
          -1 Exp[2 Pi I 7/20],
          Exp[2 Pi I 7/20],
          Exp[2 Pi I 2/5],
          -1 Exp[2 Pi I 2/5],
          (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
          (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
          Exp[2 Pi I/20],
          -1 Exp[2 Pi I/20],
          Exp[2 Pi I 3/5],
          -1 Exp[2 Pi I 3/5],
          Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I 3/20],
          -1 Exp[2 Pi I/5],
          Exp[2 Pi I/5]
        },
        "conjugate_of" -> "1E9hu",
        "dim" -> 1,
        "display" -> "{}^{2}E_{9/2,u}",
        "frobenius_schur" -> 0,
        "id" -> "2E9hu",
        "image" -> "C_20",
        "kernel" -> "n03",
        "label" -> "2E_9/2,u",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I 3/20]}},
            {{Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/5]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {{Exp[2 Pi I 2/5]}},
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}},
            {{(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}},
            {{-1 Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 7/20]}},
            {{Exp[2 Pi I 2/5]}},
            {{-1 Exp[2 Pi I 2/5]}},
            {
              {
                (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
              }
            },
            {{Exp[2 Pi I/20]}},
            {{-1 Exp[2 Pi I/20]}},
            {{Exp[2 Pi I 3/5]}},
            {{-1 Exp[2 Pi I 3/5]}},
            {{Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I 3/20]}},
            {{-1 Exp[2 Pi I/5]}},
            {{Exp[2 Pi I/5]}}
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
    "vector_irreps" -> "rotation/C10h#/character_table/irreps"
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
      "1E1hg",
      "2E1hg",
      "1E3hg",
      "2E3hg",
      "1E5hg",
      "2E5hg",
      "1E7hg",
      "2E7hg",
      "1E9hg",
      "2E9hg",
      "1E1hu",
      "2E1hu",
      "1E3hu",
      "2E3hu",
      "1E5hu",
      "2E5hu",
      "1E7hu",
      "2E7hu",
      "1E9hu",
      "2E9hu"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "Ag",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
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
        "a" -> "Ag",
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
        "a" -> "Ag",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ag",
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
        "a" -> "Ag",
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
        "a" -> "Bg",
        "b" -> "1E1hg",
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
        "a" -> "Bg",
        "b" -> "2E1hg",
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
        "a" -> "Bg",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1hu",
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
        "a" -> "Bg",
        "b" -> "2E1hu",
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
        "a" -> "Bg",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E7hg",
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
        "a" -> "1E1g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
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
        "a" -> "1E1g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E7hu",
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
        "a" -> "1E1g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1g",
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
        "a" -> "1E1g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E7hg",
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
        "a" -> "2E1g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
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
        "a" -> "2E1g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E7hu",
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
        "a" -> "2E1g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1g",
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
        "a" -> "1E2g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5hg",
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
        "a" -> "1E2g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E7hg",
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
        "a" -> "1E2g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5hu",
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
        "a" -> "1E2g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E7hu",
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
        "a" -> "1E2g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5hg",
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
        "a" -> "2E2g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E7hg",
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
        "a" -> "2E2g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5hu",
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
        "a" -> "2E2g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E7hu",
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
        "a" -> "2E2g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3hg",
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
        "a" -> "1E3g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5hg",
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
        "a" -> "1E3g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3hu",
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
        "a" -> "1E3g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5hu",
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
        "a" -> "1E3g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3hg",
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
        "a" -> "2E3g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5hg",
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
        "a" -> "2E3g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3hu",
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
        "a" -> "2E3g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5hu",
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
        "a" -> "2E3g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1hg",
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
        "a" -> "1E4g",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3hg",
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
        "a" -> "1E4g",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1hu",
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
        "a" -> "1E4g",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3hu",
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
        "a" -> "1E4g",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1hg",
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
        "a" -> "2E4g",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3hg",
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
        "a" -> "2E4g",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1hu",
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
        "a" -> "2E4g",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3hu",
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
        "a" -> "2E4g",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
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
        "a" -> "Au",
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
        "a" -> "Au",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Au",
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
        "a" -> "Au",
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
        "a" -> "Bu",
        "b" -> "1E1hg",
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
        "a" -> "Bu",
        "b" -> "2E1hg",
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
        "a" -> "Bu",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E1hu",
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
        "a" -> "Bu",
        "b" -> "2E1hu",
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
        "a" -> "Bu",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E7hg",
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
        "a" -> "1E1u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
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
        "a" -> "1E1u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E7hu",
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
        "a" -> "1E1u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1u",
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
        "a" -> "1E1u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E7hg",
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
        "a" -> "2E1u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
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
        "a" -> "2E1u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E7hu",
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
        "a" -> "2E1u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1u",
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
        "a" -> "1E2u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5hg",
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
        "a" -> "1E2u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E7hg",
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
        "a" -> "1E2u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5hu",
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
        "a" -> "1E2u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E7hu",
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
        "a" -> "1E2u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5hg",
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
        "a" -> "2E2u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E7hg",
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
        "a" -> "2E2u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5hu",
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
        "a" -> "2E2u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E7hu",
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
        "a" -> "2E2u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E3hg",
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
        "a" -> "1E3u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5hg",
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
        "a" -> "1E3u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E3hu",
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
        "a" -> "1E3u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5hu",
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
        "a" -> "1E3u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E3hg",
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
        "a" -> "2E3u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5hg",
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
        "a" -> "2E3u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E3hu",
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
        "a" -> "2E3u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5hu",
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
        "a" -> "2E3u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E1hg",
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
        "a" -> "1E4u",
        "b" -> "2E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E3hg",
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
        "a" -> "1E4u",
        "b" -> "2E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E1hu",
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
        "a" -> "1E4u",
        "b" -> "2E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E3hu",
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
        "a" -> "1E4u",
        "b" -> "2E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E1hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E1hg",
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
        "a" -> "2E4u",
        "b" -> "1E3hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E3hg",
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
        "a" -> "2E4u",
        "b" -> "1E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E7hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E9hg",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hu",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E1hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E1hu",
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
        "a" -> "2E4u",
        "b" -> "1E3hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E3hu",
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
        "a" -> "2E4u",
        "b" -> "1E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E7hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E7hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3hg",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E1hg",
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
        "a" -> "1E1hg",
        "b" -> "2E1hg",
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
        "a" -> "1E1hg",
        "b" -> "1E3hg",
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
        "a" -> "1E1hg",
        "b" -> "2E3hg",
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
        "a" -> "1E1hg",
        "b" -> "1E5hg",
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
        "a" -> "1E1hg",
        "b" -> "2E5hg",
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
        "a" -> "1E1hg",
        "b" -> "1E7hg",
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
        "a" -> "1E1hg",
        "b" -> "2E7hg",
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
        "a" -> "1E1hg",
        "b" -> "1E9hg",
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
        "a" -> "1E1hg",
        "b" -> "2E9hg",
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
        "a" -> "1E1hg",
        "b" -> "1E1hu",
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
        "a" -> "1E1hg",
        "b" -> "2E1hu",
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
        "a" -> "1E1hg",
        "b" -> "1E3hu",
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
        "a" -> "1E1hg",
        "b" -> "2E3hu",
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
        "a" -> "1E1hg",
        "b" -> "1E5hu",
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
        "a" -> "1E1hg",
        "b" -> "2E5hu",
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
        "a" -> "1E1hg",
        "b" -> "1E7hu",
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
        "a" -> "1E1hg",
        "b" -> "2E7hu",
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
        "a" -> "1E1hg",
        "b" -> "1E9hu",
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
        "a" -> "1E1hg",
        "b" -> "2E9hu",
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
        "a" -> "2E1hg",
        "b" -> "2E1hg",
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
        "a" -> "2E1hg",
        "b" -> "1E3hg",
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
        "a" -> "2E1hg",
        "b" -> "2E3hg",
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
        "a" -> "2E1hg",
        "b" -> "1E5hg",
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
        "a" -> "2E1hg",
        "b" -> "2E5hg",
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
        "a" -> "2E1hg",
        "b" -> "1E7hg",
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
        "a" -> "2E1hg",
        "b" -> "2E7hg",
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
        "a" -> "2E1hg",
        "b" -> "1E9hg",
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
        "a" -> "2E1hg",
        "b" -> "2E9hg",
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
        "a" -> "2E1hg",
        "b" -> "1E1hu",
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
        "a" -> "2E1hg",
        "b" -> "2E1hu",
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
        "a" -> "2E1hg",
        "b" -> "1E3hu",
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
        "a" -> "2E1hg",
        "b" -> "2E3hu",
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
        "a" -> "2E1hg",
        "b" -> "1E5hu",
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
        "a" -> "2E1hg",
        "b" -> "2E5hu",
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
        "a" -> "2E1hg",
        "b" -> "1E7hu",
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
        "a" -> "2E1hg",
        "b" -> "2E7hu",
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
        "a" -> "2E1hg",
        "b" -> "1E9hu",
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
        "a" -> "2E1hg",
        "b" -> "2E9hu",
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
        "a" -> "1E3hg",
        "b" -> "1E3hg",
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
        "a" -> "1E3hg",
        "b" -> "2E3hg",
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
        "a" -> "1E3hg",
        "b" -> "1E5hg",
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
        "a" -> "1E3hg",
        "b" -> "2E5hg",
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
        "a" -> "1E3hg",
        "b" -> "1E7hg",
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
        "a" -> "1E3hg",
        "b" -> "2E7hg",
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
        "a" -> "1E3hg",
        "b" -> "1E9hg",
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
        "a" -> "1E3hg",
        "b" -> "2E9hg",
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
        "a" -> "1E3hg",
        "b" -> "1E1hu",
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
        "a" -> "1E3hg",
        "b" -> "2E1hu",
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
        "a" -> "1E3hg",
        "b" -> "1E3hu",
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
        "a" -> "1E3hg",
        "b" -> "2E3hu",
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
        "a" -> "1E3hg",
        "b" -> "1E5hu",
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
        "a" -> "1E3hg",
        "b" -> "2E5hu",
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
        "a" -> "1E3hg",
        "b" -> "1E7hu",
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
        "a" -> "1E3hg",
        "b" -> "2E7hu",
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
        "a" -> "1E3hg",
        "b" -> "1E9hu",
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
        "a" -> "1E3hg",
        "b" -> "2E9hu",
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
        "a" -> "2E3hg",
        "b" -> "2E3hg",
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
        "a" -> "2E3hg",
        "b" -> "1E5hg",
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
        "a" -> "2E3hg",
        "b" -> "2E5hg",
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
        "a" -> "2E3hg",
        "b" -> "1E7hg",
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
        "a" -> "2E3hg",
        "b" -> "2E7hg",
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
        "a" -> "2E3hg",
        "b" -> "1E9hg",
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
        "a" -> "2E3hg",
        "b" -> "2E9hg",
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
        "a" -> "2E3hg",
        "b" -> "1E1hu",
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
        "a" -> "2E3hg",
        "b" -> "2E1hu",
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
        "a" -> "2E3hg",
        "b" -> "1E3hu",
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
        "a" -> "2E3hg",
        "b" -> "2E3hu",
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
        "a" -> "2E3hg",
        "b" -> "1E5hu",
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
        "a" -> "2E3hg",
        "b" -> "2E5hu",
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
        "a" -> "2E3hg",
        "b" -> "1E7hu",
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
        "a" -> "2E3hg",
        "b" -> "2E7hu",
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
        "a" -> "2E3hg",
        "b" -> "1E9hu",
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
        "a" -> "2E3hg",
        "b" -> "2E9hu",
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
        "a" -> "1E5hg",
        "b" -> "1E5hg",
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
        "a" -> "1E5hg",
        "b" -> "2E5hg",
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
        "a" -> "1E5hg",
        "b" -> "1E7hg",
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
        "a" -> "1E5hg",
        "b" -> "2E7hg",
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
        "a" -> "1E5hg",
        "b" -> "1E9hg",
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
        "a" -> "1E5hg",
        "b" -> "2E9hg",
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
        "a" -> "1E5hg",
        "b" -> "1E1hu",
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
        "a" -> "1E5hg",
        "b" -> "2E1hu",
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
        "a" -> "1E5hg",
        "b" -> "1E3hu",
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
        "a" -> "1E5hg",
        "b" -> "2E3hu",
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
        "a" -> "1E5hg",
        "b" -> "1E5hu",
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
        "a" -> "1E5hg",
        "b" -> "2E5hu",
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
        "a" -> "1E5hg",
        "b" -> "1E7hu",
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
        "a" -> "1E5hg",
        "b" -> "2E7hu",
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
        "a" -> "1E5hg",
        "b" -> "1E9hu",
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
        "a" -> "1E5hg",
        "b" -> "2E9hu",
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
        "a" -> "2E5hg",
        "b" -> "2E5hg",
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
        "a" -> "2E5hg",
        "b" -> "1E7hg",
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
        "a" -> "2E5hg",
        "b" -> "2E7hg",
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
        "a" -> "2E5hg",
        "b" -> "1E9hg",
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
        "a" -> "2E5hg",
        "b" -> "2E9hg",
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
        "a" -> "2E5hg",
        "b" -> "1E1hu",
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
        "a" -> "2E5hg",
        "b" -> "2E1hu",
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
        "a" -> "2E5hg",
        "b" -> "1E3hu",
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
        "a" -> "2E5hg",
        "b" -> "2E3hu",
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
        "a" -> "2E5hg",
        "b" -> "1E5hu",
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
        "a" -> "2E5hg",
        "b" -> "2E5hu",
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
        "a" -> "2E5hg",
        "b" -> "1E7hu",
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
        "a" -> "2E5hg",
        "b" -> "2E7hu",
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
        "a" -> "2E5hg",
        "b" -> "1E9hu",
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
        "a" -> "2E5hg",
        "b" -> "2E9hu",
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
        "a" -> "1E7hg",
        "b" -> "1E7hg",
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
        "a" -> "1E7hg",
        "b" -> "2E7hg",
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
        "a" -> "1E7hg",
        "b" -> "1E9hg",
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
        "a" -> "1E7hg",
        "b" -> "2E9hg",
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
        "a" -> "1E7hg",
        "b" -> "1E1hu",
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
        "a" -> "1E7hg",
        "b" -> "2E1hu",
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
        "a" -> "1E7hg",
        "b" -> "1E3hu",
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
        "a" -> "1E7hg",
        "b" -> "2E3hu",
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
        "a" -> "1E7hg",
        "b" -> "1E5hu",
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
        "a" -> "1E7hg",
        "b" -> "2E5hu",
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
        "a" -> "1E7hg",
        "b" -> "1E7hu",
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
        "a" -> "1E7hg",
        "b" -> "2E7hu",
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
        "a" -> "1E7hg",
        "b" -> "1E9hu",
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
        "a" -> "1E7hg",
        "b" -> "2E9hu",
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
        "a" -> "2E7hg",
        "b" -> "2E7hg",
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
        "a" -> "2E7hg",
        "b" -> "1E9hg",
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
        "a" -> "2E7hg",
        "b" -> "2E9hg",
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
        "a" -> "2E7hg",
        "b" -> "1E1hu",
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
        "a" -> "2E7hg",
        "b" -> "2E1hu",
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
        "a" -> "2E7hg",
        "b" -> "1E3hu",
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
        "a" -> "2E7hg",
        "b" -> "2E3hu",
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
        "a" -> "2E7hg",
        "b" -> "1E5hu",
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
        "a" -> "2E7hg",
        "b" -> "2E5hu",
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
        "a" -> "2E7hg",
        "b" -> "1E7hu",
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
        "a" -> "2E7hg",
        "b" -> "2E7hu",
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
        "a" -> "2E7hg",
        "b" -> "1E9hu",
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
        "a" -> "2E7hg",
        "b" -> "2E9hu",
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
        "a" -> "1E9hg",
        "b" -> "1E9hg",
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
        "a" -> "1E9hg",
        "b" -> "2E9hg",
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
        "a" -> "1E9hg",
        "b" -> "1E1hu",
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
        "a" -> "1E9hg",
        "b" -> "2E1hu",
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
        "a" -> "1E9hg",
        "b" -> "1E3hu",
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
        "a" -> "1E9hg",
        "b" -> "2E3hu",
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
        "a" -> "1E9hg",
        "b" -> "1E5hu",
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
        "a" -> "1E9hg",
        "b" -> "2E5hu",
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
        "a" -> "1E9hg",
        "b" -> "1E7hu",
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
        "a" -> "1E9hg",
        "b" -> "2E7hu",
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
        "a" -> "1E9hg",
        "b" -> "1E9hu",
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
        "a" -> "1E9hg",
        "b" -> "2E9hu",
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
        "a" -> "2E9hg",
        "b" -> "2E9hg",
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
        "a" -> "2E9hg",
        "b" -> "1E1hu",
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
        "a" -> "2E9hg",
        "b" -> "2E1hu",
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
        "a" -> "2E9hg",
        "b" -> "1E3hu",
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
        "a" -> "2E9hg",
        "b" -> "2E3hu",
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
        "a" -> "2E9hg",
        "b" -> "1E5hu",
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
        "a" -> "2E9hg",
        "b" -> "2E5hu",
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
        "a" -> "2E9hg",
        "b" -> "1E7hu",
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
        "a" -> "2E9hg",
        "b" -> "2E7hu",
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
        "a" -> "2E9hg",
        "b" -> "1E9hu",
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
        "a" -> "2E9hg",
        "b" -> "2E9hu",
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
        "a" -> "1E1hu",
        "b" -> "1E1hu",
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
        "a" -> "1E1hu",
        "b" -> "2E1hu",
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
        "a" -> "1E1hu",
        "b" -> "1E3hu",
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
        "a" -> "1E1hu",
        "b" -> "2E3hu",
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
        "a" -> "1E1hu",
        "b" -> "1E5hu",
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
        "a" -> "1E1hu",
        "b" -> "2E5hu",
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
        "a" -> "1E1hu",
        "b" -> "1E7hu",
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
        "a" -> "1E1hu",
        "b" -> "2E7hu",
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
        "a" -> "1E1hu",
        "b" -> "1E9hu",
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
        "a" -> "1E1hu",
        "b" -> "2E9hu",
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
        "a" -> "2E1hu",
        "b" -> "2E1hu",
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
        "a" -> "2E1hu",
        "b" -> "1E3hu",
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
        "a" -> "2E1hu",
        "b" -> "2E3hu",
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
        "a" -> "2E1hu",
        "b" -> "1E5hu",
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
        "a" -> "2E1hu",
        "b" -> "2E5hu",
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
        "a" -> "2E1hu",
        "b" -> "1E7hu",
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
        "a" -> "2E1hu",
        "b" -> "2E7hu",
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
        "a" -> "2E1hu",
        "b" -> "1E9hu",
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
        "a" -> "2E1hu",
        "b" -> "2E9hu",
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
        "a" -> "1E3hu",
        "b" -> "1E3hu",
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
        "a" -> "1E3hu",
        "b" -> "2E3hu",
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
        "a" -> "1E3hu",
        "b" -> "1E5hu",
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
        "a" -> "1E3hu",
        "b" -> "2E5hu",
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
        "a" -> "1E3hu",
        "b" -> "1E7hu",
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
        "a" -> "1E3hu",
        "b" -> "2E7hu",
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
        "a" -> "1E3hu",
        "b" -> "1E9hu",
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
        "a" -> "1E3hu",
        "b" -> "2E9hu",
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
        "a" -> "2E3hu",
        "b" -> "2E3hu",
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
        "a" -> "2E3hu",
        "b" -> "1E5hu",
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
        "a" -> "2E3hu",
        "b" -> "2E5hu",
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
        "a" -> "2E3hu",
        "b" -> "1E7hu",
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
        "a" -> "2E3hu",
        "b" -> "2E7hu",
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
        "a" -> "2E3hu",
        "b" -> "1E9hu",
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
        "a" -> "2E3hu",
        "b" -> "2E9hu",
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
        "a" -> "1E5hu",
        "b" -> "1E5hu",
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
        "a" -> "1E5hu",
        "b" -> "2E5hu",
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
        "a" -> "1E5hu",
        "b" -> "1E7hu",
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
        "a" -> "1E5hu",
        "b" -> "2E7hu",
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
        "a" -> "1E5hu",
        "b" -> "1E9hu",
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
        "a" -> "1E5hu",
        "b" -> "2E9hu",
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
        "a" -> "2E5hu",
        "b" -> "2E5hu",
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
        "a" -> "2E5hu",
        "b" -> "1E7hu",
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
        "a" -> "2E5hu",
        "b" -> "2E7hu",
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
        "a" -> "2E5hu",
        "b" -> "1E9hu",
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
        "a" -> "2E5hu",
        "b" -> "2E9hu",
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
        "a" -> "1E7hu",
        "b" -> "1E7hu",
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
        "a" -> "1E7hu",
        "b" -> "2E7hu",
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
        "a" -> "1E7hu",
        "b" -> "1E9hu",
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
        "a" -> "1E7hu",
        "b" -> "2E9hu",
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
        "a" -> "2E7hu",
        "b" -> "2E7hu",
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
        "a" -> "2E7hu",
        "b" -> "1E9hu",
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
        "a" -> "2E7hu",
        "b" -> "2E9hu",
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
        "a" -> "1E9hu",
        "b" -> "1E9hu",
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
        "a" -> "1E9hu",
        "b" -> "2E9hu",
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
        "a" -> "2E9hu",
        "b" -> "2E9hu",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1g",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>
    },
    "vector_products" -> "rotation/C10h#/clebsch_gordan/products"
  |>,
  "elements" -> <|
    "count" -> 40,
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
        "class_label" -> "C_10",
        "euler_sign" -> 1,
        "index" -> 2,
        "inverse" -> 18,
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
        "class_label" -> "bar C_10",
        "euler_sign" -> -1,
        "index" -> 3,
        "inverse" -> 19,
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
        "class_id" -> "C5",
        "class_label" -> "C_5",
        "euler_sign" -> 1,
        "index" -> 4,
        "inverse" -> 16,
        "matrix" -> {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {1, 5},
        "symbol" -> "C_5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 2,
        "class_id" -> "bC5",
        "class_label" -> "bar C_5",
        "euler_sign" -> -1,
        "index" -> 5,
        "inverse" -> 17,
        "matrix" -> {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {6, 5},
        "symbol" -> "bar C_5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 3,
        "class_id" -> "C103",
        "class_label" -> "C_10^3",
        "euler_sign" -> 1,
        "index" -> 6,
        "inverse" -> 14,
        "matrix" -> {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {3, 10},
        "symbol" -> "C_10^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 3,
        "class_id" -> "bC103",
        "class_label" -> "bar C_10^3",
        "euler_sign" -> -1,
        "index" -> 7,
        "inverse" -> 15,
        "matrix" -> {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {13, 10},
        "symbol" -> "bar C_10^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 4,
        "class_id" -> "C52",
        "class_label" -> "C_5^2",
        "euler_sign" -> 1,
        "index" -> 8,
        "inverse" -> 12,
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
        "base" -> 4,
        "class_id" -> "bC52",
        "class_label" -> "bar C_5^2",
        "euler_sign" -> -1,
        "index" -> 9,
        "inverse" -> 13,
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
        "base" -> 5,
        "class_id" -> "C2",
        "class_label" -> "C_2",
        "euler_sign" -> 1,
        "index" -> 10,
        "inverse" -> 11,
        "matrix" -> {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 5,
        "class_id" -> "bC2",
        "class_label" -> "bar C_2",
        "euler_sign" -> -1,
        "index" -> 11,
        "inverse" -> 10,
        "matrix" -> {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 6,
        "class_id" -> "C53",
        "class_label" -> "C_5^3",
        "euler_sign" -> 1,
        "index" -> 12,
        "inverse" -> 8,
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
        "base" -> 6,
        "class_id" -> "bC53",
        "class_label" -> "bar C_5^3",
        "euler_sign" -> -1,
        "index" -> 13,
        "inverse" -> 9,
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
        "base" -> 7,
        "class_id" -> "C107",
        "class_label" -> "C_10^7",
        "euler_sign" -> 1,
        "index" -> 14,
        "inverse" -> 6,
        "matrix" -> {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {17, 10},
        "symbol" -> "C_10^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 7,
        "class_id" -> "bC107",
        "class_label" -> "bar C_10^7",
        "euler_sign" -> -1,
        "index" -> 15,
        "inverse" -> 7,
        "matrix" -> {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> 1,
        "su2_turn" -> {7, 10},
        "symbol" -> "bar C_10^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 8,
        "class_id" -> "C54",
        "class_label" -> "C_5^4",
        "euler_sign" -> 1,
        "index" -> 16,
        "inverse" -> 4,
        "matrix" -> {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
        "order" -> 10,
        "parity" -> 1,
        "su2_turn" -> {9, 5},
        "symbol" -> "C_5^4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 8,
        "class_id" -> "bC54",
        "class_label" -> "bar C_5^4",
        "euler_sign" -> -1,
        "index" -> 17,
        "inverse" -> 5,
        "matrix" -> {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
        "order" -> 5,
        "parity" -> 1,
        "su2_turn" -> {4, 5},
        "symbol" -> "bar C_5^4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 9,
        "class_id" -> "C109",
        "class_label" -> "C_10^9",
        "euler_sign" -> 1,
        "index" -> 18,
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
        "base" -> 9,
        "class_id" -> "bC109",
        "class_label" -> "bar C_10^9",
        "euler_sign" -> -1,
        "index" -> 19,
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
        "base" -> 10,
        "class_id" -> "i",
        "class_label" -> "i",
        "euler_sign" -> 1,
        "index" -> 20,
        "inverse" -> 20,
        "matrix" -> {{1, 0}, {0, 1}},
        "order" -> 2,
        "parity" -> -1,
        "su2_turn" -> {0, 1},
        "symbol" -> "i"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "bi",
        "class_label" -> "bar i",
        "euler_sign" -> -1,
        "index" -> 21,
        "inverse" -> 21,
        "matrix" -> {{-1, 0}, {0, -1}},
        "order" -> 2,
        "parity" -> -1,
        "su2_turn" -> {1, 1},
        "symbol" -> "bar i"
      |>,
      <|
        "bar" -> 0,
        "base" -> 11,
        "class_id" -> "sh",
        "class_label" -> "sigma_h",
        "euler_sign" -> 1,
        "index" -> 22,
        "inverse" -> 23,
        "matrix" -> {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_h"
      |>,
      <|
        "bar" -> 1,
        "base" -> 11,
        "class_id" -> "bsh",
        "class_label" -> "bar sigma_h",
        "euler_sign" -> -1,
        "index" -> 23,
        "inverse" -> 22,
        "matrix" -> {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_h"
      |>,
      <|
        "bar" -> 0,
        "base" -> 12,
        "class_id" -> "S10",
        "class_label" -> "S_10",
        "euler_sign" -> 1,
        "index" -> 24,
        "inverse" -> 38,
        "matrix" -> {
          {Exp[2 Pi I/5], 0},
          {0, (-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5])}
        },
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {8, 5},
        "symbol" -> "S_10"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "bS10",
        "class_label" -> "bar S_10",
        "euler_sign" -> -1,
        "index" -> 25,
        "inverse" -> 39,
        "matrix" -> {
          {-1 Exp[2 Pi I/5], 0},
          {0, (1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5])}
        },
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {3, 5},
        "symbol" -> "bar S_10"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "S5",
        "class_label" -> "S_5",
        "euler_sign" -> 1,
        "index" -> 26,
        "inverse" -> 36,
        "matrix" -> {{Exp[2 Pi I 3/20], 0}, {0, -1 Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {17, 10},
        "symbol" -> "S_5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 13,
        "class_id" -> "bS5",
        "class_label" -> "bar S_5",
        "euler_sign" -> -1,
        "index" -> 27,
        "inverse" -> 37,
        "matrix" -> {{-1 Exp[2 Pi I 3/20], 0}, {0, Exp[2 Pi I 7/20]}},
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {7, 10},
        "symbol" -> "bar S_5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 14,
        "class_id" -> "S103",
        "class_label" -> "S_10^3",
        "euler_sign" -> 1,
        "index" -> 28,
        "inverse" -> 34,
        "matrix" -> {{-1 Exp[2 Pi I 3/5], 0}, {0, -1 Exp[2 Pi I 2/5]}},
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {9, 5},
        "symbol" -> "S_10^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 14,
        "class_id" -> "bS103",
        "class_label" -> "bar S_10^3",
        "euler_sign" -> -1,
        "index" -> 29,
        "inverse" -> 35,
        "matrix" -> {{Exp[2 Pi I 3/5], 0}, {0, Exp[2 Pi I 2/5]}},
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {4, 5},
        "symbol" -> "bar S_10^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 15,
        "class_id" -> "S57",
        "class_label" -> "S_5^7",
        "euler_sign" -> 1,
        "index" -> 30,
        "inverse" -> 32,
        "matrix" -> {
          {Exp[2 Pi I/20], 0},
          {
            0,
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20])
          }
        },
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {19, 10},
        "symbol" -> "S_5^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "bS57",
        "class_label" -> "bar S_5^7",
        "euler_sign" -> -1,
        "index" -> 31,
        "inverse" -> 33,
        "matrix" -> {
          {-1 Exp[2 Pi I/20], 0},
          {
            0,
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20])
          }
        },
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {9, 10},
        "symbol" -> "bar S_5^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "S53",
        "class_label" -> "S_5^3",
        "euler_sign" -> 1,
        "index" -> 32,
        "inverse" -> 30,
        "matrix" -> {
          {
            (Exp[2 Pi I/20] + -1 Exp[2 Pi I 3/20] + Exp[2 Pi I 5/20] + -1 Exp[2 Pi I 7/20]),
            0
          },
          {0, Exp[2 Pi I/20]}
        },
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {1, 10},
        "symbol" -> "S_5^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 16,
        "class_id" -> "bS53",
        "class_label" -> "bar S_5^3",
        "euler_sign" -> -1,
        "index" -> 33,
        "inverse" -> 31,
        "matrix" -> {
          {
            (-1 Exp[2 Pi I/20] + Exp[2 Pi I 3/20] + -1 Exp[2 Pi I 5/20] + Exp[2 Pi I 7/20]),
            0
          },
          {0, -1 Exp[2 Pi I/20]}
        },
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {11, 10},
        "symbol" -> "bar S_5^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 17,
        "class_id" -> "S107",
        "class_label" -> "S_10^7",
        "euler_sign" -> 1,
        "index" -> 34,
        "inverse" -> 28,
        "matrix" -> {{-1 Exp[2 Pi I 2/5], 0}, {0, -1 Exp[2 Pi I 3/5]}},
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {1, 5},
        "symbol" -> "S_10^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 17,
        "class_id" -> "bS107",
        "class_label" -> "bar S_10^7",
        "euler_sign" -> -1,
        "index" -> 35,
        "inverse" -> 29,
        "matrix" -> {{Exp[2 Pi I 2/5], 0}, {0, Exp[2 Pi I 3/5]}},
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {6, 5},
        "symbol" -> "bar S_10^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 18,
        "class_id" -> "S59",
        "class_label" -> "S_5^9",
        "euler_sign" -> 1,
        "index" -> 36,
        "inverse" -> 26,
        "matrix" -> {{-1 Exp[2 Pi I 7/20], 0}, {0, Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {3, 10},
        "symbol" -> "S_5^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "bS59",
        "class_label" -> "bar S_5^9",
        "euler_sign" -> -1,
        "index" -> 37,
        "inverse" -> 27,
        "matrix" -> {{Exp[2 Pi I 7/20], 0}, {0, -1 Exp[2 Pi I 3/20]}},
        "order" -> 20,
        "parity" -> -1,
        "su2_turn" -> {13, 10},
        "symbol" -> "bar S_5^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "S109",
        "class_label" -> "S_10^9",
        "euler_sign" -> 1,
        "index" -> 38,
        "inverse" -> 24,
        "matrix" -> {
          {(-1 + -1 Exp[2 Pi I/5] + -1 Exp[2 Pi I 2/5] + -1 Exp[2 Pi I 3/5]), 0},
          {0, Exp[2 Pi I/5]}
        },
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {2, 5},
        "symbol" -> "S_10^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "bS109",
        "class_label" -> "bar S_10^9",
        "euler_sign" -> -1,
        "index" -> 39,
        "inverse" -> 25,
        "matrix" -> {
          {(1 + Exp[2 Pi I/5] + Exp[2 Pi I 2/5] + Exp[2 Pi I 3/5]), 0},
          {0, -1 Exp[2 Pi I/5]}
        },
        "order" -> 10,
        "parity" -> -1,
        "su2_turn" -> {7, 5},
        "symbol" -> "bar S_10^9"
      |>
    },
    "multiplication_table" -> {
      {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
      {1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34, 37, 36, 39, 38},
      {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 12, 14, 15, 16, 17, 18, 19, 0, 1, 32, 33, 25, 24, 26, 27, 28, 29, 30, 31, 20, 21, 34, 35, 36, 37, 38, 39, 22, 23},
      {3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 12, 13, 15, 14, 17, 16, 19, 18, 1, 0, 33, 32, 24, 25, 27, 26, 29, 28, 31, 30, 21, 20, 35, 34, 37, 36, 39, 38, 23, 22},
      {4, 5, 6, 7, 8, 9, 10, 11, 13, 12, 15, 14, 16, 17, 18, 19, 0, 1, 2, 3, 34, 35, 27, 26, 28, 29, 30, 31, 20, 21, 32, 33, 36, 37, 38, 39, 22, 23, 25, 24},
      {5, 4, 7, 6, 9, 8, 11, 10, 12, 13, 14, 15, 17, 16, 19, 18, 1, 0, 3, 2, 35, 34, 26, 27, 29, 28, 31, 30, 21, 20, 33, 32, 37, 36, 39, 38, 23, 22, 24, 25},
      {6, 7, 8, 9, 10, 11, 13, 12, 15, 14, 17, 16, 18, 19, 0, 1, 2, 3, 4, 5, 36, 37, 29, 28, 30, 31, 20, 21, 32, 33, 34, 35, 38, 39, 22, 23, 25, 24, 27, 26},
      {7, 6, 9, 8, 11, 10, 12, 13, 14, 15, 16, 17, 19, 18, 1, 0, 3, 2, 5, 4, 37, 36, 28, 29, 31, 30, 21, 20, 33, 32, 35, 34, 39, 38, 23, 22, 24, 25, 26, 27},
      {8, 9, 10, 11, 13, 12, 15, 14, 17, 16, 19, 18, 0, 1, 2, 3, 4, 5, 6, 7, 38, 39, 31, 30, 20, 21, 32, 33, 34, 35, 36, 37, 22, 23, 25, 24, 27, 26, 29, 28},
      {9, 8, 11, 10, 12, 13, 14, 15, 16, 17, 18, 19, 1, 0, 3, 2, 5, 4, 7, 6, 39, 38, 30, 31, 21, 20, 33, 32, 35, 34, 37, 36, 23, 22, 24, 25, 26, 27, 28, 29},
      {10, 11, 13, 12, 15, 14, 17, 16, 19, 18, 1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 22, 23, 21, 20, 32, 33, 34, 35, 36, 37, 38, 39, 25, 24, 27, 26, 29, 28, 31, 30},
      {11, 10, 12, 13, 14, 15, 16, 17, 18, 19, 0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 23, 22, 20, 21, 33, 32, 35, 34, 37, 36, 39, 38, 24, 25, 26, 27, 28, 29, 30, 31},
      {12, 13, 14, 15, 16, 17, 18, 19, 0, 1, 2, 3, 5, 4, 7, 6, 9, 8, 11, 10, 24, 25, 32, 33, 35, 34, 37, 36, 39, 38, 23, 22, 26, 27, 28, 29, 30, 31, 20, 21},
      {13, 12, 15, 14, 17, 16, 19, 18, 1, 0, 3, 2, 4, 5, 6, 7, 8, 9, 10, 11, 25, 24, 33, 32, 34, 35, 36, 37, 38, 39, 22, 23, 27, 26, 29, 28, 31, 30, 21, 20},
      {14, 15, 16, 17, 18, 19, 0, 1, 2, 3, 4, 5, 7, 6, 9, 8, 11, 10, 12, 13, 26, 27, 34, 35, 37, 36, 39, 38, 23, 22, 24, 25, 28, 29, 30, 31, 20, 21, 32, 33},
      {15, 14, 17, 16, 19, 18, 1, 0, 3, 2, 5, 4, 6, 7, 8, 9, 10, 11, 13, 12, 27, 26, 35, 34, 36, 37, 38, 39, 22, 23, 25, 24, 29, 28, 31, 30, 21, 20, 33, 32},
      {16, 17, 18, 19, 0, 1, 2, 3, 4, 5, 6, 7, 9, 8, 11, 10, 12, 13, 14, 15, 28, 29, 36, 37, 39, 38, 23, 22, 24, 25, 26, 27, 30, 31, 20, 21, 32, 33, 34, 35},
      {17, 16, 19, 18, 1, 0, 3, 2, 5, 4, 7, 6, 8, 9, 10, 11, 13, 12, 15, 14, 29, 28, 37, 36, 38, 39, 22, 23, 25, 24, 27, 26, 31, 30, 21, 20, 33, 32, 35, 34},
      {18, 19, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10, 12, 13, 14, 15, 16, 17, 30, 31, 38, 39, 23, 22, 24, 25, 26, 27, 28, 29, 20, 21, 32, 33, 34, 35, 36, 37},
      {19, 18, 1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10, 11, 13, 12, 15, 14, 17, 16, 31, 30, 39, 38, 22, 23, 25, 24, 27, 26, 29, 28, 21, 20, 33, 32, 35, 34, 37, 36},
      {20, 21, 32, 33, 34, 35, 36, 37, 38, 39, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 0, 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 2, 3, 4, 5, 6, 7, 8, 9},
      {21, 20, 33, 32, 35, 34, 37, 36, 39, 38, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 1, 0, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 3, 2, 5, 4, 7, 6, 9, 8},
      {22, 23, 25, 24, 27, 26, 29, 28, 31, 30, 21, 20, 32, 33, 34, 35, 36, 37, 38, 39, 10, 11, 1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 13, 12, 15, 14, 17, 16, 19, 18},
      {23, 22, 24, 25, 26, 27, 28, 29, 30, 31, 20, 21, 33, 32, 35, 34, 37, 36, 39, 38, 11, 10, 0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 12, 13, 14, 15, 16, 17, 18, 19},
      {24, 25, 26, 27, 28, 29, 30, 31, 20, 21, 32, 33, 35, 34, 37, 36, 39, 38, 23, 22, 12, 13, 2, 3, 5, 4, 7, 6, 9, 8, 11, 10, 14, 15, 16, 17, 18, 19, 0, 1},
      {25, 24, 27, 26, 29, 28, 31, 30, 21, 20, 33, 32, 34, 35, 36, 37, 38, 39, 22, 23, 13, 12, 3, 2, 4, 5, 6, 7, 8, 9, 10, 11, 15, 14, 17, 16, 19, 18, 1, 0},
      {26, 27, 28, 29, 30, 31, 20, 21, 32, 33, 34, 35, 37, 36, 39, 38, 23, 22, 24, 25, 14, 15, 4, 5, 7, 6, 9, 8, 11, 10, 12, 13, 16, 17, 18, 19, 0, 1, 2, 3},
      {27, 26, 29, 28, 31, 30, 21, 20, 33, 32, 35, 34, 36, 37, 38, 39, 22, 23, 25, 24, 15, 14, 5, 4, 6, 7, 8, 9, 10, 11, 13, 12, 17, 16, 19, 18, 1, 0, 3, 2},
      {28, 29, 30, 31, 20, 21, 32, 33, 34, 35, 36, 37, 39, 38, 23, 22, 24, 25, 26, 27, 16, 17, 6, 7, 9, 8, 11, 10, 12, 13, 14, 15, 18, 19, 0, 1, 2, 3, 4, 5},
      {29, 28, 31, 30, 21, 20, 33, 32, 35, 34, 37, 36, 38, 39, 22, 23, 25, 24, 27, 26, 17, 16, 7, 6, 8, 9, 10, 11, 13, 12, 15, 14, 19, 18, 1, 0, 3, 2, 5, 4},
      {30, 31, 20, 21, 32, 33, 34, 35, 36, 37, 38, 39, 23, 22, 24, 25, 26, 27, 28, 29, 18, 19, 8, 9, 11, 10, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7},
      {31, 30, 21, 20, 33, 32, 35, 34, 37, 36, 39, 38, 22, 23, 25, 24, 27, 26, 29, 28, 19, 18, 9, 8, 10, 11, 13, 12, 15, 14, 17, 16, 1, 0, 3, 2, 5, 4, 7, 6},
      {32, 33, 34, 35, 36, 37, 38, 39, 22, 23, 25, 24, 26, 27, 28, 29, 30, 31, 20, 21, 2, 3, 13, 12, 14, 15, 16, 17, 18, 19, 0, 1, 4, 5, 6, 7, 8, 9, 10, 11},
      {33, 32, 35, 34, 37, 36, 39, 38, 23, 22, 24, 25, 27, 26, 29, 28, 31, 30, 21, 20, 3, 2, 12, 13, 15, 14, 17, 16, 19, 18, 1, 0, 5, 4, 7, 6, 9, 8, 11, 10},
      {34, 35, 36, 37, 38, 39, 22, 23, 25, 24, 27, 26, 28, 29, 30, 31, 20, 21, 32, 33, 4, 5, 15, 14, 16, 17, 18, 19, 0, 1, 2, 3, 6, 7, 8, 9, 10, 11, 13, 12},
      {35, 34, 37, 36, 39, 38, 23, 22, 24, 25, 26, 27, 29, 28, 31, 30, 21, 20, 33, 32, 5, 4, 14, 15, 17, 16, 19, 18, 1, 0, 3, 2, 7, 6, 9, 8, 11, 10, 12, 13},
      {36, 37, 38, 39, 22, 23, 25, 24, 27, 26, 29, 28, 30, 31, 20, 21, 32, 33, 34, 35, 6, 7, 17, 16, 18, 19, 0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 13, 12, 15, 14},
      {37, 36, 39, 38, 23, 22, 24, 25, 26, 27, 28, 29, 31, 30, 21, 20, 33, 32, 35, 34, 7, 6, 16, 17, 19, 18, 1, 0, 3, 2, 5, 4, 9, 8, 11, 10, 12, 13, 14, 15},
      {38, 39, 22, 23, 25, 24, 27, 26, 29, 28, 31, 30, 20, 21, 32, 33, 34, 35, 36, 37, 8, 9, 19, 18, 0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 13, 12, 15, 14, 17, 16},
      {39, 38, 23, 22, 24, 25, 26, 27, 28, 29, 30, 31, 21, 20, 33, 32, 35, 34, 37, 36, 9, 8, 18, 19, 1, 0, 3, 2, 5, 4, 7, 6, 11, 10, 12, 13, 14, 15, 16, 17}
    }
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
      "1E1hg",
      "2E1hg",
      "1E3hg",
      "2E3hg",
      "1E5hg",
      "2E5hg",
      "1E7hg",
      "2E7hg",
      "1E9hg",
      "2E9hg",
      "1E1hu",
      "2E1hu",
      "1E3hu",
      "2E3hu",
      "1E5hu",
      "2E5hu",
      "1E7hu",
      "2E7hu",
      "1E9hu",
      "2E9hu"
    },
    "kind" -> "table",
    "n_irreps" -> 40,
    "products" -> {
      <|
        "a" -> "Ag",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ag",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4g",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Au",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Bu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E1hg",
        "diagonal" -> False,
        "display" -> "2E_7/2,u",
        "terms" -> {<|"irrep" -> "2E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "2E_9/2,u",
        "terms" -> {<|"irrep" -> "2E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "2E_5/2,u",
        "terms" -> {<|"irrep" -> "2E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "1E_9/2,u",
        "terms" -> {<|"irrep" -> "1E9hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "2E_3/2,u",
        "terms" -> {<|"irrep" -> "2E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "1E_7/2,u",
        "terms" -> {<|"irrep" -> "1E7hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_1/2,u",
        "terms" -> {<|"irrep" -> "2E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_5/2,u",
        "terms" -> {<|"irrep" -> "1E5hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_1/2,u",
        "terms" -> {<|"irrep" -> "1E1hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_3/2,u",
        "terms" -> {<|"irrep" -> "1E3hu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_7/2,g",
        "terms" -> {<|"irrep" -> "2E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_9/2,g",
        "terms" -> {<|"irrep" -> "2E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_5/2,g",
        "terms" -> {<|"irrep" -> "2E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_9/2,g",
        "terms" -> {<|"irrep" -> "1E9hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_3/2,g",
        "terms" -> {<|"irrep" -> "2E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_7/2,g",
        "terms" -> {<|"irrep" -> "1E7hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_1/2,g",
        "terms" -> {<|"irrep" -> "2E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_5/2,g",
        "terms" -> {<|"irrep" -> "1E5hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_1/2,g",
        "terms" -> {<|"irrep" -> "1E1hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4u",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_3/2,g",
        "terms" -> {<|"irrep" -> "1E3hg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "antisymmetric" -> {},
        "b" -> "1E1hg",
        "diagonal" -> True,
        "display" -> "1E_1g",
        "symmetric" -> {<|"irrep" -> "1E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E1hg",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "antisymmetric" -> {},
        "b" -> "2E1hg",
        "diagonal" -> True,
        "display" -> "2E_1g",
        "symmetric" -> {<|"irrep" -> "2E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E3hg",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "antisymmetric" -> {},
        "b" -> "1E3hg",
        "diagonal" -> True,
        "display" -> "1E_3g",
        "symmetric" -> {<|"irrep" -> "1E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E3hg",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "antisymmetric" -> {},
        "b" -> "2E3hg",
        "diagonal" -> True,
        "display" -> "2E_3g",
        "symmetric" -> {<|"irrep" -> "2E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E5hg",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "antisymmetric" -> {},
        "b" -> "1E5hg",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E5hg",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "antisymmetric" -> {},
        "b" -> "2E5hg",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E7hg",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "antisymmetric" -> {},
        "b" -> "1E7hg",
        "diagonal" -> True,
        "display" -> "2E_3g",
        "symmetric" -> {<|"irrep" -> "2E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E7hg",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "antisymmetric" -> {},
        "b" -> "2E7hg",
        "diagonal" -> True,
        "display" -> "1E_3g",
        "symmetric" -> {<|"irrep" -> "1E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E9hg",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "antisymmetric" -> {},
        "b" -> "1E9hg",
        "diagonal" -> True,
        "display" -> "2E_1g",
        "symmetric" -> {<|"irrep" -> "2E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E9hg",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "antisymmetric" -> {},
        "b" -> "2E9hg",
        "diagonal" -> True,
        "display" -> "1E_1g",
        "symmetric" -> {<|"irrep" -> "1E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E1hu",
        "diagonal" -> False,
        "display" -> "2E_4u",
        "terms" -> {<|"irrep" -> "2E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "B_u",
        "terms" -> {<|"irrep" -> "Bu", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "2E_3u",
        "terms" -> {<|"irrep" -> "2E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "1E_4u",
        "terms" -> {<|"irrep" -> "1E4u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "2E_2u",
        "terms" -> {<|"irrep" -> "2E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "1E_3u",
        "terms" -> {<|"irrep" -> "1E3u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_1u",
        "terms" -> {<|"irrep" -> "2E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_2u",
        "terms" -> {<|"irrep" -> "1E2u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "A_u",
        "terms" -> {<|"irrep" -> "Au", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hg",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_1u",
        "terms" -> {<|"irrep" -> "1E1u", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "antisymmetric" -> {},
        "b" -> "1E1hu",
        "diagonal" -> True,
        "display" -> "1E_1g",
        "symmetric" -> {<|"irrep" -> "1E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "2E1hu",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "antisymmetric" -> {},
        "b" -> "2E1hu",
        "diagonal" -> True,
        "display" -> "2E_1g",
        "symmetric" -> {<|"irrep" -> "2E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "1E3hu",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "antisymmetric" -> {},
        "b" -> "1E3hu",
        "diagonal" -> True,
        "display" -> "1E_3g",
        "symmetric" -> {<|"irrep" -> "1E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "2E3hu",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "antisymmetric" -> {},
        "b" -> "2E3hu",
        "diagonal" -> True,
        "display" -> "2E_3g",
        "symmetric" -> {<|"irrep" -> "2E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "1E5hu",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "B_g",
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "antisymmetric" -> {},
        "b" -> "1E5hu",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "b" -> "2E5hu",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "2E_4g",
        "terms" -> {<|"irrep" -> "2E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_3g",
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hu",
        "antisymmetric" -> {},
        "b" -> "2E5hu",
        "diagonal" -> True,
        "display" -> "B_g",
        "symmetric" -> {<|"irrep" -> "Bg", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "Bg", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hu",
        "b" -> "1E7hu",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "1E_4g",
        "terms" -> {<|"irrep" -> "1E4g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_3g",
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hu",
        "antisymmetric" -> {},
        "b" -> "1E7hu",
        "diagonal" -> True,
        "display" -> "2E_3g",
        "symmetric" -> {<|"irrep" -> "2E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hu",
        "b" -> "2E7hu",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "2E_2g",
        "terms" -> {<|"irrep" -> "2E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E7hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "2E_1g",
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hu",
        "antisymmetric" -> {},
        "b" -> "2E7hu",
        "diagonal" -> True,
        "display" -> "1E_3g",
        "symmetric" -> {<|"irrep" -> "1E3g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hu",
        "b" -> "1E9hu",
        "diagonal" -> False,
        "display" -> "1E_1g",
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E7hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "1E_2g",
        "terms" -> {<|"irrep" -> "1E2g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hu",
        "antisymmetric" -> {},
        "b" -> "1E9hu",
        "diagonal" -> True,
        "display" -> "2E_1g",
        "symmetric" -> {<|"irrep" -> "2E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1g", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E9hu",
        "b" -> "2E9hu",
        "diagonal" -> False,
        "display" -> "A_g",
        "terms" -> {<|"irrep" -> "Ag", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E9hu",
        "antisymmetric" -> {},
        "b" -> "2E9hu",
        "diagonal" -> True,
        "display" -> "1E_1g",
        "symmetric" -> {<|"irrep" -> "1E1g", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1g", "mult" -> 1|>}
      |>
    },
    "vector_products" -> "rotation/C10h#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_20 x Z_2",
    "alternative_names" -> {},
    "altmann_T" -> 68,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {
          "C10",
          "bC10",
          "C103",
          "bC103",
          "C107",
          "bC107",
          "C109",
          "bC109",
          "S5",
          "bS5",
          "S57",
          "bS57",
          "S53",
          "bS53",
          "S59",
          "bS59"
        },
        {"C5", "bC52", "bC53", "C54"},
        {"bC5", "C52", "C53", "bC54"},
        {"C2", "bC2", "sh", "bsh"},
        {"i", "bi"},
        {"S10", "bS10", "S103", "bS103", "S107", "bS107", "S109", "bS109"}
      },
      "induced_class_orbits" -> {
        {"E"},
        {"bE"},
        {"C10", "C109"},
        {"bC10", "bC109"},
        {"C5", "C54"},
        {"bC5", "bC54"},
        {"C103", "C107"},
        {"bC103", "bC107"},
        {"C52", "C53"},
        {"bC52", "bC53"},
        {"C2", "bC2"},
        {"i"},
        {"bi"},
        {"sh", "bsh"},
        {"S10", "S109"},
        {"bS10", "bS109"},
        {"S5", "S59"},
        {"bS5", "bS59"},
        {"S103", "S107"},
        {"bS103", "bS107"},
        {"S57", "S53"},
        {"bS57", "bS53"}
      },
      "induced_irrep_orbits" -> {
        {"Ag"},
        {"Bg"},
        {"1E1g", "2E1g"},
        {"1E2g", "2E2g"},
        {"1E3g", "2E3g"},
        {"1E4g", "2E4g"},
        {"Au"},
        {"Bu"},
        {"1E1u", "2E1u"},
        {"1E2u", "2E2u"},
        {"1E3u", "2E3u"},
        {"1E4u", "2E4u"},
        {"1E1hg", "2E1hg"},
        {"1E3hg", "2E3hg"},
        {"1E5hg", "2E5hg"},
        {"1E7hg", "2E7hg"},
        {"1E9hg", "2E9hg"},
        {"1E1hu", "2E1hu"},
        {"1E3hu", "2E3hu"},
        {"1E5hu", "2E5hu"},
        {"1E7hu", "2E7hu"},
        {"1E9hu", "2E9hu"}
      },
      "induced_order" -> 2,
      "inner_order" -> 1,
      "irrep_orbits" -> {
        {"Ag"},
        {"Bg"},
        {"1E1g", "2E1g", "1E3g", "2E3g"},
        {"1E2g", "2E2g", "1E4g", "2E4g"},
        {"Au", "Bu"},
        {"1E1u", "2E1u", "1E2u", "2E2u", "1E3u", "2E3u", "1E4u", "2E4u"},
        {
          "1E1hg",
          "2E1hg",
          "1E3hg",
          "2E3hg",
          "1E7hg",
          "2E7hg",
          "1E9hg",
          "2E9hg",
          "1E1hu",
          "2E1hu",
          "1E3hu",
          "2E3hu",
          "1E7hu",
          "2E7hu",
          "1E9hu",
          "2E9hu"
        },
        {"1E5hg", "2E5hg", "1E5hu", "2E5hu"}
      },
      "order" -> 32,
      "outer_order" -> 32
    |>,
    "center" -> <|
      "double_class" -> "2C10h",
      "index" -> 1,
      "node" -> "n15",
      "order" -> 40,
      "symbol" -> "2C_10h"
    |>,
    "centralizer" -> <|"normalizer_index" -> 2, "symbol" -> "2C_infh"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "C1",
      "index" -> 40,
      "node" -> "n00",
      "order" -> 1,
      "symbol" -> "C_1"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/C10h#",
    "gap_smallgroup_id" -> {40, 9},
    "hermann_mauguin" -> "^d10/m",
    "hk" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
    "normalizer" -> <|
      "index" -> <|"reason" -> "continuous-group", "value" -> Null|>,
      "symbol" -> "2D_infh"
    |>,
    "order" -> 40,
    "product_form" -> <|
      "count" -> <|"direct" -> 9, "semidirect" -> 0|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {
              "C10",
              "C103",
              "C107",
              "C109",
              "C2",
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "bC10",
              "bC103",
              "bC107",
              "bC109",
              "bC2",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE"
            },
            "class_size" -> 1,
            "double_class" -> "2C10",
            "node" -> "n12",
            "order" -> 20,
            "symbol" -> "2C_10"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "double_class" -> "S2",
            "node" -> "n02",
            "order" -> 2,
            "symbol" -> "C_i"
          |>,
          "symbol" -> "2C_10 x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {
              "C10",
              "C103",
              "C107",
              "C109",
              "C2",
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "bC10",
              "bC103",
              "bC107",
              "bC109",
              "bC2",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE"
            },
            "class_size" -> 1,
            "double_class" -> "2C10",
            "node" -> "n12",
            "order" -> 20,
            "symbol" -> "2C_10"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bi"},
            "class_size" -> 1,
            "double_class" -> "S2b",
            "node" -> "n03",
            "order" -> 2,
            "symbol" -> "C_ib"
          |>,
          "symbol" -> "2C_10 x C_ib"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "S5",
              "S53",
              "S57",
              "S59",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE",
              "bS5",
              "bS53",
              "bS57",
              "bS59",
              "bsh",
              "sh"
            },
            "class_size" -> 1,
            "double_class" -> "2C5h",
            "node" -> "n14",
            "order" -> 20,
            "symbol" -> "2C_5h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "i"},
            "class_size" -> 1,
            "double_class" -> "S2",
            "node" -> "n02",
            "order" -> 2,
            "symbol" -> "C_i"
          |>,
          "symbol" -> "2C_5h x C_i"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "S5",
              "S53",
              "S57",
              "S59",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE",
              "bS5",
              "bS53",
              "bS57",
              "bS59",
              "bsh",
              "sh"
            },
            "class_size" -> 1,
            "double_class" -> "2C5h",
            "node" -> "n14",
            "order" -> 20,
            "symbol" -> "2C_5h"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bi"},
            "class_size" -> 1,
            "double_class" -> "S2b",
            "node" -> "n03",
            "order" -> 2,
            "symbol" -> "C_ib"
          |>,
          "symbol" -> "2C_5h x C_ib"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C52", "C53", "E", "S10", "S109", "bC5", "bC54", "bS103", "bS107", "i"},
            "class_size" -> 1,
            "double_class" -> "S10",
            "node" -> "n10",
            "order" -> 10,
            "symbol" -> "S_10"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "class_size" -> 1,
            "double_class" -> "2C2",
            "node" -> "n04",
            "order" -> 4,
            "symbol" -> "2C_2"
          |>,
          "symbol" -> "S_10 x 2C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C52", "C53", "E", "S10", "S109", "bC5", "bC54", "bS103", "bS107", "i"},
            "class_size" -> 1,
            "double_class" -> "S10",
            "node" -> "n10",
            "order" -> 10,
            "symbol" -> "S_10"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bE", "bsh", "sh"},
            "class_size" -> 1,
            "double_class" -> "2C1v",
            "node" -> "n06",
            "order" -> 4,
            "symbol" -> "2C_s"
          |>,
          "symbol" -> "S_10 x 2C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C52", "C53", "E", "S103", "S107", "bC5", "bC54", "bS10", "bS109", "bi"},
            "class_size" -> 1,
            "double_class" -> "S10b",
            "node" -> "n11",
            "order" -> 10,
            "symbol" -> "S_10b"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "class_size" -> 1,
            "double_class" -> "2C2",
            "node" -> "n04",
            "order" -> 4,
            "symbol" -> "2C_2"
          |>,
          "symbol" -> "S_10b x 2C_2"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C52", "C53", "E", "S103", "S107", "bC5", "bC54", "bS10", "bS109", "bi"},
            "class_size" -> 1,
            "double_class" -> "S10b",
            "node" -> "n11",
            "order" -> 10,
            "symbol" -> "S_10b"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bE", "bsh", "sh"},
            "class_size" -> 1,
            "double_class" -> "2C1v",
            "node" -> "n06",
            "order" -> 4,
            "symbol" -> "2C_s"
          |>,
          "symbol" -> "S_10b x 2C_s"
        |>,
        <|
          "H" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE", "bi", "bsh", "i", "sh"},
            "class_size" -> 1,
            "double_class" -> "2C2h",
            "node" -> "n08",
            "order" -> 8,
            "symbol" -> "2C_2h"
          |>,
          "K" -> <|
            "class_ids" -> {"C52", "C53", "E", "bC5", "bC54"},
            "class_size" -> 1,
            "double_class" -> "C5",
            "node" -> "n07",
            "order" -> 5,
            "symbol" -> "C_5"
          |>,
          "symbol" -> "2C_2h x C_5"
        |>
      },
      "semidirect" -> {},
      "su2_subgroup" -> <|
        "double_class" -> "2C10",
        "improper_complements" -> {
          <|"double_class" -> "S2", "kind" -> "direct", "node" -> "n02", "symbol" -> "C_i"|>,
          <|"double_class" -> "S2b", "kind" -> "direct", "node" -> "n03", "symbol" -> "C_ib"|>
        },
        "index" -> 2,
        "node" -> "n12",
        "symbol" -> "2C_10"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {2}, "order" -> 2|>,
    "su2_subgroup" -> "2C_10",
    "symbol" -> "2C_10h",
    "symmetry_number" -> "rotation/C10h#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/C10h#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
        <|"degree" -> 20, "poly" -> <|"0" -> 1|>|>,
        <|"degree" -> 20, "poly" -> <|"20" -> 1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {2, 20},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 20,
      "relation" -> <|
        "degree" -> 40,
        "terms" -> {
          <|"exponents" -> {0, 1, 1}, "value" -> -1|>,
          <|"exponents" -> {20, 0, 0}, "value" -> 1|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 10, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 10, "poly" -> <|"10" -> 1|>|>
          },
          "hilbert_series" -> <|"denominator" -> {2, 20}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2}|>,
          "irrep" -> "B_g",
          "irrep_id" -> "Bg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"2" -> 1|>|>,
            <|"degree" -> 18, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_1g",
          "irrep_id" -> "1E1g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 18, "poly" -> <|"18" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_1g",
          "irrep_id" -> "2E1g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 4, "poly" -> <|"4" -> 1|>|>,
            <|"degree" -> 16, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_2g",
          "irrep_id" -> "1E2g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 4, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 16, "poly" -> <|"16" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_2g",
          "irrep_id" -> "2E2g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 6, "poly" -> <|"6" -> 1|>|>,
            <|"degree" -> 14, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_3g",
          "irrep_id" -> "1E3g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 6, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 14, "poly" -> <|"14" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_3g",
          "irrep_id" -> "2E3g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 8, "poly" -> <|"8" -> 1|>|>,
            <|"degree" -> 12, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_4g",
          "irrep_id" -> "1E4g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 8, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 12, "poly" -> <|"12" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_4g",
          "irrep_id" -> "2E4g"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 1, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 19, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 1, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 19, "poly" -> <|"19" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 3, "poly" -> <|"3" -> 1|>|>,
            <|"degree" -> 17, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 3, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 17, "poly" -> <|"17" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 5, "poly" -> <|"5" -> 1|>|>,
            <|"degree" -> 15, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 5, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 15, "poly" -> <|"15" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 7, "poly" -> <|"7" -> 1|>|>,
            <|"degree" -> 13, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 7, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 13, "poly" -> <|"13" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"9" -> 1|>|>,
            <|"degree" -> 11, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|"denominator" -> {2, 20}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 11, "poly" -> <|"11" -> 1|>|>
          },
          "hilbert_series" -> <|"denominator" -> {2, 20}, "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>
      },
      "type" -> "A_19"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_1/2,u",
          "irrep_id" -> "1E1hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_1/2,u",
          "irrep_id" -> "2E1hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_3/2,u",
          "irrep_id" -> "1E3hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_3/2,u",
          "irrep_id" -> "2E3hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "1E_5/2,u",
          "irrep_id" -> "1E5hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "2E_5/2,u",
          "irrep_id" -> "2E5hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_7/2,u",
          "irrep_id" -> "1E7hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_7/2,u",
          "irrep_id" -> "2E7hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "1E_9/2,u",
          "irrep_id" -> "1E9hu"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {20}, "numerator" -> {1}|>,
          "irrep" -> "2E_9/2,u",
          "irrep_id" -> "2E9hu"
        |>
      },
      "levels" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E1hg", "2E1hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E3hg", "2E3hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "kind" -> "complex pair",
          "members" -> {"1E5hg", "2E5hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E7hg", "2E7hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E9hg", "2E9hg"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E1hu", "2E1hu"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E3hu", "2E3hu"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "kind" -> "complex pair",
          "members" -> {"1E5hu", "2E5hu"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E7hu", "2E7hu"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 20},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"1E9hu", "2E9hu"}
        |>
      }
    |>,
    "vector_pairs" -> "rotation/C10h#/invariants/vector_pairs"
  |>,
  "jj_configurations" -> <|
    "levels" -> {
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E1hg", "2E1hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E1hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E3hg", "2E3hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E3hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E5hg", "2E5hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E5hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E7hg", "2E7hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E7hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E9hg", "2E9hg"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E9hg", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9hg", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E1hu", "2E1hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E1hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E3hu", "2E3hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E3hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E3hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E5hu", "2E5hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E5hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E5hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E7hu", "2E7hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E7hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E7hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"1E9hu", "2E9hu"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "1E9hu", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9hu", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>
        }
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2C10h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 1,
        "level" -> "1E1hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E1hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E3hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E3hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E5hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E5hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E7hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E7hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E9hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E9hg",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E1hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E1hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E3hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E3hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E5hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E5hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E7hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E7hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "1E9hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "2E9hu",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ag", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 2|>,
            <|"irrep" -> "1E1g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "dipolar" -> 3,
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "octupolar" -> 0,
          "operator_span" -> 4,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 4, 0, 4, 0}|>,
          "polar" -> <|"count" -> {2, 0, 4, 0, 4}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 4, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4}|>
        |>
      |>,
      <|
        "dimension" -> 4,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ag", "multiplicity" -> 4|>,
            <|"irrep" -> "1E1g", "multiplicity" -> 3|>,
            <|"irrep" -> "1E2g", "multiplicity" -> 2|>,
            <|"irrep" -> "1E3g", "multiplicity" -> 1|>
          }
        |>,
        "properties" -> <|
          "first_rank_splitting" -> 0,
          "g_matrix_rank" -> 3,
          "operator_span" -> 10,
          "splits_first_order" -> <|"axial" -> {1}, "polar" -> {0, 2}|>
        |>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 10, 0, 16, 0}|>,
          "polar" -> <|"count" -> {4, 0, 14, 0, 16}|>
        |>,
        "series" -> <|
          "axial" -> <|"denominator" -> {2, 10}, "numerator" -> {0, 10, 0, 6, 0, 0, 0, 2, 0, 10, 0, 4}|>,
          "polar" -> <|"denominator" -> {2, 10}, "numerator" -> {4, 0, 10, 0, 2, 0, 0, 0, 6, 0, 10}|>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/C10h#/orbifold",
  "schema" -> "point-group-atlas/double/group/1",
  "spin_orbit_levels" -> <|
    "levels" -> {
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_g",
        "orbital_id" -> "Ag",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "B_g",
        "orbital_id" -> "Bg",
        "terms" -> {
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_1g",
        "orbital_id" -> "1E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_1g",
        "orbital_id" -> "2E1g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_2g",
        "orbital_id" -> "1E2g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_2g",
        "orbital_id" -> "2E2g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_3g",
        "orbital_id" -> "1E3g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "A_g", "irrep_id" -> "Ag", "multiplicity" -> 1|>,
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_3g",
        "orbital_id" -> "2E3g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1g", "irrep_id" -> "1E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2g", "irrep_id" -> "1E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_4g",
        "orbital_id" -> "1E4g",
        "terms" -> {
          <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "B_g", "irrep_id" -> "Bg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1g", "irrep_id" -> "2E1g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2g", "irrep_id" -> "2E2g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3g", "irrep_id" -> "1E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3g", "irrep_id" -> "2E3g", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4g", "irrep_id" -> "1E4g", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4g", "irrep_id" -> "2E4g", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_4g",
        "orbital_id" -> "2E4g",
        "terms" -> {
          <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A_u",
        "orbital_id" -> "Au",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "B_u",
        "orbital_id" -> "Bu",
        "terms" -> {
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_1u",
        "orbital_id" -> "1E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_1u",
        "orbital_id" -> "2E1u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_2u",
        "orbital_id" -> "1E2u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_2u",
        "orbital_id" -> "2E2u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_3u",
        "orbital_id" -> "1E3u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "A_u", "irrep_id" -> "Au", "multiplicity" -> 1|>,
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_3u",
        "orbital_id" -> "2E3u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1u", "irrep_id" -> "1E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2u", "irrep_id" -> "1E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_4u",
        "orbital_id" -> "1E4u",
        "terms" -> {
          <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "B_u", "irrep_id" -> "Bu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1u", "irrep_id" -> "2E1u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2u", "irrep_id" -> "2E2u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3u", "irrep_id" -> "1E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3u", "irrep_id" -> "2E3u", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4u", "irrep_id" -> "1E4u", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4u", "irrep_id" -> "2E4u", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_4u",
        "orbital_id" -> "2E4u",
        "terms" -> {
          <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "multiplicity" -> 1|>,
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
                "dim" -> 1,
                "irrep" -> "1E_1/2,g",
                "irrep_id" -> "1E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,g",
                "irrep_id" -> "2E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_g",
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
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_1/2,u",
                "irrep_id" -> "1E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "p_z", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,u",
                "irrep_id" -> "2E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "p_z", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_u",
            "orbital_id" -> "Au"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_1/2,u",
                "irrep_id" -> "1E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_3/2,u",
                "irrep_id" -> "1E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_1u",
            "orbital_id" -> "1E1u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,u",
                "irrep_id" -> "2E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "p_x", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_3/2,u",
                "irrep_id" -> "2E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "p_x", "twoMs" -> -1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "p_y", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_1u",
            "orbital_id" -> "2E1u"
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
                "dim" -> 1,
                "irrep" -> "1E_1/2,g",
                "irrep_id" -> "1E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,g",
                "irrep_id" -> "2E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_g",
            "orbital_id" -> "Ag"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_1/2,g",
                "irrep_id" -> "1E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_3/2,g",
                "irrep_id" -> "1E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_1g",
            "orbital_id" -> "1E1g"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,g",
                "irrep_id" -> "2E1hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "d_yz", "twoMs" -> 1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "d_zx", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_3/2,g",
                "irrep_id" -> "2E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_yz", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "d_zx", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_1g",
            "orbital_id" -> "2E1g"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_3/2,g",
                "irrep_id" -> "1E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> -1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_5/2,g",
                "irrep_id" -> "1E5hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_2g",
            "orbital_id" -> "1E2g"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_3/2,g",
                "irrep_id" -> "2E3hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "d_x2-y2", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_5/2,g",
                "irrep_id" -> "2E5hg",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "d_x2-y2", "twoMs" -> -1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "d_xy", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_2g",
            "orbital_id" -> "2E2g"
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
                "dim" -> 1,
                "irrep" -> "1E_1/2,u",
                "irrep_id" -> "1E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "f_z3", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,u",
                "irrep_id" -> "2E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "f_z3", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A_u",
            "orbital_id" -> "Au"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_1/2,u",
                "irrep_id" -> "1E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_3/2,u",
                "irrep_id" -> "1E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_1u",
            "orbital_id" -> "1E1u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_1/2,u",
                "irrep_id" -> "2E1hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_xz2", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_3/2,u",
                "irrep_id" -> "2E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_xz2", "twoMs" -> -1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_yz2", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_1u",
            "orbital_id" -> "2E1u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_3/2,u",
                "irrep_id" -> "1E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_5/2,u",
                "irrep_id" -> "1E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_2u",
            "orbital_id" -> "1E2u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_3/2,u",
                "irrep_id" -> "2E3hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_z(x2-y2)", "twoMs" -> 1|>,
                      <|"c" -> 2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_5/2,u",
                "irrep_id" -> "2E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_z(x2-y2)", "twoMs" -> -1|>,
                      <|"c" -> -2 Exp[2 Pi I/4], "function" -> "f_xyz", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_2u",
            "orbital_id" -> "2E2u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "1E_5/2,u",
                "irrep_id" -> "1E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "1E_7/2,u",
                "irrep_id" -> "1E7hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_3u",
            "orbital_id" -> "1E3u"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "2E_5/2,u",
                "irrep_id" -> "2E5hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> -1, "function" -> "f_x(x2-3y2)", "twoMs" -> 1|>,
                      <|"c" -> Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> 1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "2E_7/2,u",
                "irrep_id" -> "2E7hu",
                "kappa" -> 1,
                "vectors" -> {
                  <|
                    "components" -> {
                      <|"c" -> 1, "function" -> "f_x(x2-3y2)", "twoMs" -> -1|>,
                      <|"c" -> -1 Exp[2 Pi I/4], "function" -> "f_y(3x2-y2)", "twoMs" -> -1|>
                    },
                    "mu" -> 1
                  |>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_3u",
            "orbital_id" -> "2E3u"
          |>
        },
        "shell" -> "f"
      |>
    }
  |>,
  "subduction_basis" -> <|
    "allowed_m" -> <|
      "modulus" -> 20,
      "residues" -> {
        <|"irrep" -> "1E_1/2,g", "irrep_id" -> "1E1hg", "residues" -> {1}|>,
        <|"irrep" -> "2E_1/2,g", "irrep_id" -> "2E1hg", "residues" -> {19}|>,
        <|"irrep" -> "1E_3/2,g", "irrep_id" -> "1E3hg", "residues" -> {3}|>,
        <|"irrep" -> "2E_3/2,g", "irrep_id" -> "2E3hg", "residues" -> {17}|>,
        <|"irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg", "residues" -> {5}|>,
        <|"irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg", "residues" -> {15}|>,
        <|"irrep" -> "1E_7/2,g", "irrep_id" -> "1E7hg", "residues" -> {7}|>,
        <|"irrep" -> "2E_7/2,g", "irrep_id" -> "2E7hg", "residues" -> {13}|>,
        <|"irrep" -> "1E_9/2,g", "irrep_id" -> "1E9hg", "residues" -> {9}|>,
        <|"irrep" -> "2E_9/2,g", "irrep_id" -> "2E9hg", "residues" -> {11}|>,
        <|"irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu", "residues" -> {}|>,
        <|"irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu", "residues" -> {}|>,
        <|"irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu", "residues" -> {}|>,
        <|"irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu", "residues" -> {}|>,
        <|"irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu", "residues" -> {}|>,
        <|"irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu", "residues" -> {}|>,
        <|"irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu", "residues" -> {}|>,
        <|"irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu", "residues" -> {}|>,
        <|"irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu", "residues" -> {}|>,
        <|"irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu", "residues" -> {}|>
      }
    |>,
    "closed_form" -> <|
      "abelian_index" -> 1,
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
      "flip" -> <|"reason" -> "not-defined-for-family", "value" -> Null|>,
      "multiplicity" -> {
        <|
          "formula" -> "floor(2J/20) + floor((2J+1)/20) + 1",
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg"
        |>,
        <|
          "formula" -> "floor(2J/20) + floor((2J+1)/20) + 1",
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg"
        |>,
        <|
          "formula" -> "floor((2J+3)/20) + floor((2J+17)/20)",
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg"
        |>,
        <|
          "formula" -> "floor((2J+3)/20) + floor((2J+17)/20)",
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg"
        |>,
        <|"formula" -> "floor((2J+5)/10)", "irrep" -> "1E_5/2,g", "irrep_id" -> "1E5hg"|>,
        <|"formula" -> "floor((2J+5)/10)", "irrep" -> "2E_5/2,g", "irrep_id" -> "2E5hg"|>,
        <|
          "formula" -> "floor((2J+7)/20) + floor((2J+13)/20)",
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg"
        |>,
        <|
          "formula" -> "floor((2J+7)/20) + floor((2J+13)/20)",
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg"
        |>,
        <|
          "formula" -> "floor((2J+9)/20) + floor((2J+11)/20)",
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "formula" -> "floor((2J+9)/20) + floor((2J+11)/20)",
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>,
        <|"formula" -> "0", "irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu"|>,
        <|"formula" -> "0", "irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu"|>,
        <|"formula" -> "0", "irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu"|>,
        <|"formula" -> "0", "irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu"|>,
        <|"formula" -> "0", "irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu"|>,
        <|"formula" -> "0", "irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu"|>
      },
      "parity_label_map" -> <|
        "1E_1/2,g" -> "1E_1/2,u",
        "1E_1/2,u" -> "1E_1/2,g",
        "1E_3/2,g" -> "1E_3/2,u",
        "1E_3/2,u" -> "1E_3/2,g",
        "1E_5/2,g" -> "1E_5/2,u",
        "1E_5/2,u" -> "1E_5/2,g",
        "1E_7/2,g" -> "1E_7/2,u",
        "1E_7/2,u" -> "1E_7/2,g",
        "1E_9/2,g" -> "1E_9/2,u",
        "1E_9/2,u" -> "1E_9/2,g",
        "2E_1/2,g" -> "2E_1/2,u",
        "2E_1/2,u" -> "2E_1/2,g",
        "2E_3/2,g" -> "2E_3/2,u",
        "2E_3/2,u" -> "2E_3/2,g",
        "2E_5/2,g" -> "2E_5/2,u",
        "2E_5/2,u" -> "2E_5/2,g",
        "2E_7/2,g" -> "2E_7/2,u",
        "2E_7/2,u" -> "2E_7/2,g",
        "2E_9/2,g" -> "2E_9/2,u",
        "2E_9/2,u" -> "2E_9/2,g"
      |>,
      "parity_rule" -> "D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity",
      "structure_theorem" -> "A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>"
    |>,
    "enumerated" -> <|
      "block_count" -> 132,
      "blocks" -> {
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -19,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 19,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -19,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg",
          "kappa" -> 3,
          "kind" -> "single_ket",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 21|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 19,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg",
          "kappa" -> 3,
          "kind" -> "single_ket",
          "seed_twoM" -> -21,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -21|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg",
          "kappa" -> 2,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 20},
      "numerators" -> {
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_1/2,g",
          "irrep_id" -> "1E1hg"
        |>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_1/2,g",
          "irrep_id" -> "2E1hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_3/2,g",
          "irrep_id" -> "1E3hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_3/2,g",
          "irrep_id" -> "2E3hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_5/2,g",
          "irrep_id" -> "1E5hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_5/2,g",
          "irrep_id" -> "2E5hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "1E_7/2,g",
          "irrep_id" -> "1E7hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "2E_7/2,g",
          "irrep_id" -> "2E7hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "1E_9/2,g",
          "irrep_id" -> "1E9hg"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "2E_9/2,g",
          "irrep_id" -> "2E9hg"
        |>,
        <|"coefficients" -> {}, "irrep" -> "1E_1/2,u", "irrep_id" -> "1E1hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_1/2,u", "irrep_id" -> "2E1hu"|>,
        <|"coefficients" -> {}, "irrep" -> "1E_3/2,u", "irrep_id" -> "1E3hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_3/2,u", "irrep_id" -> "2E3hu"|>,
        <|"coefficients" -> {}, "irrep" -> "1E_5/2,u", "irrep_id" -> "1E5hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_5/2,u", "irrep_id" -> "2E5hu"|>,
        <|"coefficients" -> {}, "irrep" -> "1E_7/2,u", "irrep_id" -> "1E7hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_7/2,u", "irrep_id" -> "2E7hu"|>,
        <|"coefficients" -> {}, "irrep" -> "1E_9/2,u", "irrep_id" -> "1E9hu"|>,
        <|"coefficients" -> {}, "irrep" -> "2E_9/2,u", "irrep_id" -> "2E9hu"|>
      }
    |>,
    "integer_J" -> "rotation/C10h#/subduction_basis",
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
        "normalizer_order" -> 40,
        "preimage_node" -> "n01",
        "subgroup" -> <|"double_class" -> "C1", "index" -> 40, "order" -> 1, "symbol" -> "C_1"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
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
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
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
            "irrep" -> "1E5hg",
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
            "irrep" -> "2E5hg",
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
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
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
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
            "irrep" -> "1E5hu",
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
            "irrep" -> "2E5hu",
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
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
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 20, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/0/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 20},
        "id" -> "n02",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 20},
          "setting" -> {
            <|
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 1,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "preimage_node" -> "n05",
        "subgroup" -> <|"double_class" -> "S2", "index" -> 20, "order" -> 2, "symbol" -> "S_2"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 21},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 1,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 21},
          "setting" -> {
            <|
              "g_class" -> "bi",
              "g_index" -> 21,
              "g_symbol" -> "bar i",
              "h_index" -> 1,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "preimage_node" -> "n05",
        "subgroup" -> <|"double_class" -> "S2b", "index" -> 20, "order" -> 2, "symbol" -> "S_2b"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 11, 10},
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
                "g_index" -> 11,
                "g_symbol" -> "bar C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hg",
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
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hg",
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
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hu",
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
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hu",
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
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/1/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 10, 11},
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
              "g_index" -> 10,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hg",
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
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hu",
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
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 10, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 20, 24, 26, 28, 30},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 20, 21},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 1,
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
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 2,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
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
            "irrep" -> "1E5hg",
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
            "irrep" -> "2E5hg",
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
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
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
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
            "irrep" -> "1E5hu",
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
            "irrep" -> "2E5hu",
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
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
        "subgroup" -> <|"double_class" -> "2S2", "index" -> 10, "order" -> 4, "symbol" -> "2S_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 23, 22},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "bsh",
                "g_index" -> 23,
                "g_symbol" -> "bar sigma_h",
                "h_index" -> 2,
                "h_symbol" -> "sigma_v"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hg",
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
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hg",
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
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                    "N" -> 1,
                    "irrep" -> "1E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hu",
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
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hu",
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
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/3/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 22, 23},
        "id" -> "n06",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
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
              "g_class" -> "sh",
              "g_index" -> 22,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
              "h_symbol" -> "sigma_v"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hg",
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
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "N" -> 1,
                "irrep" -> "2E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hu",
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
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 10, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/3/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 8, 12, 17},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 5, 8, 12, 17},
          "setting" -> {
            <|
              "g_class" -> "bC5",
              "g_index" -> 5,
              "g_symbol" -> "bar C_5",
              "h_index" -> 1,
              "h_symbol" -> "C_5"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "preimage_node" -> "n09",
        "subgroup" -> <|"double_class" -> "C5", "index" -> 8, "order" -> 5, "symbol" -> "C_5"|>,
        "transversal" -> {0, 1, 2, 3, 20, 21, 22, 23}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 11, 10, 20, 21, 23, 22},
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
                "g_index" -> 11,
                "g_symbol" -> "bar C_2",
                "h_index" -> 2,
                "h_symbol" -> "C_2"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 20,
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
                    "irrep" -> "2E1hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hg",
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
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hg",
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
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
                    "N" -> 1,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E5hu",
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
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hu",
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
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/4/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11, 20, 21, 22, 23},
        "id" -> "n08",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 10, 11, 20, 21, 22, 23},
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
              "g_index" -> 10,
              "g_symbol" -> "C_2",
              "h_index" -> 2,
              "h_symbol" -> "C_2"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 4,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hg",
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
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E5hu",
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
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C2h", "index" -> 5, "order" -> 8, "symbol" -> "2C_2h"|>,
        "transversal" -> {0, 2, 4, 6, 8},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/4/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 16, 17, 12, 13, 8, 9, 4, 5},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C54",
                "g_index" -> 16,
                "g_symbol" -> "C_5^4",
                "h_index" -> 2,
                "h_symbol" -> "C_5"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hg",
                "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hg",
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
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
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
                    "N" -> 1,
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hu",
                "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hu",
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
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/5/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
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
              "g_index" -> 4,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hg",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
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
                "N" -> 1,
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hu",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "A5h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C5", "index" -> 4, "order" -> 10, "symbol" -> "2C_5"|>,
        "transversal" -> {0, 2, 20, 22},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/5/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38},
          "setting" -> {
            <|
              "g_class" -> "bC5",
              "g_index" -> 5,
              "g_symbol" -> "bar C_5",
              "h_index" -> 1,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 5,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "preimage_node" -> "n13",
        "subgroup" -> <|"double_class" -> "S10", "index" -> 4, "order" -> 10, "symbol" -> "S_10"|>,
        "transversal" -> {0, 1, 2, 3}
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39},
          "setting" -> {
            <|
              "g_class" -> "bC5",
              "g_index" -> 5,
              "g_symbol" -> "bar C_5",
              "h_index" -> 1,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "bi",
              "g_index" -> 21,
              "g_symbol" -> "bar i",
              "h_index" -> 5,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "preimage_node" -> "n13",
        "subgroup" -> <|"double_class" -> "S10b", "index" -> 4, "order" -> 10, "symbol" -> "S_10b"|>,
        "transversal" -> {0, 1, 2, 3}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 18, 19, 16, 17, 14, 15, 12, 13, 11, 10, 8, 9, 6, 7, 4, 5, 2, 3},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C109",
                "g_index" -> 18,
                "g_symbol" -> "C_10^9",
                "h_index" -> 2,
                "h_symbol" -> "C_10"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hg",
                "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E7h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hg",
                "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E7h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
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
                    "irrep" -> "2E1h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "1E3h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hu",
                "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E7h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hu",
                "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E7h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/6/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
        "id" -> "n12",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19},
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
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hg",
            "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hg",
            "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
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
                "irrep" -> "1E1h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "2E3h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hu",
            "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hu",
            "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E7h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C10", "index" -> 2, "order" -> 20, "symbol" -> "2C_10"|>,
        "transversal" -> {0, 20},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/6/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 16, 17, 12, 13, 8, 9, 4, 5, 20, 21, 38, 39, 34, 35, 28, 29, 24, 25},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C54",
                "g_index" -> 16,
                "g_symbol" -> "C_5^4",
                "h_index" -> 2,
                "h_symbol" -> "C_5"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 20,
                "g_symbol" -> "i",
                "h_index" -> 10,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "1E3hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hg",
                "terms" -> {<|"irrep" -> "A5hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "A5hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hg",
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
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "2E3hg", "multiplicity" -> 1|>}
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
                    "N" -> 1,
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "1E3hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hu",
                "terms" -> {<|"irrep" -> "A5hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A5hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "A5hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E7hu",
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
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "2E3hu", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/7/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39},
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
              "g_index" -> 4,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 10,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "2E3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hg",
            "terms" -> {<|"irrep" -> "A5hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "A5hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hg",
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
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "1E3hg", "multiplicity" -> 1|>}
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
                "N" -> 1,
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "2E3hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hu",
            "terms" -> {<|"irrep" -> "A5hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "A5hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E7hu",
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
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "1E3hu", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2S10", "index" -> 2, "order" -> 20, "symbol" -> "2S_10"|>,
        "transversal" -> {0, 2},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/7/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 16, 17, 12, 13, 8, 9, 4, 5, 23, 22, 36, 37, 32, 33, 30, 31, 26, 27},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C54",
                "g_index" -> 16,
                "g_symbol" -> "C_5^4",
                "h_index" -> 2,
                "h_symbol" -> "C_5"
              |>,
              <|
                "g_class" -> "bsh",
                "g_index" -> 23,
                "g_symbol" -> "bar sigma_h",
                "h_index" -> 10,
                "h_symbol" -> "sigma_h"
              |>
            },
            "subduction" -> {
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hg",
                "terms" -> {<|"irrep" -> "E1hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "E1hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3hg",
                "terms" -> {<|"irrep" -> "E3hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "E3hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hg",
                "terms" -> {<|"irrep" -> "E5hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "E5hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hg",
                "terms" -> {<|"irrep" -> "E7hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "E7hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E9hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hg",
                "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E9hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hg",
                "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E9hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
                "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E9hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E3hu",
                "terms" -> {<|"irrep" -> "E7hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E7hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "E7hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hu",
                "terms" -> {<|"irrep" -> "E5hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E5hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "E5hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hu",
                "terms" -> {<|"irrep" -> "E3hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E3hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "E3hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E9hu",
                "terms" -> {<|"irrep" -> "E1hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E1hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E9hu",
                "terms" -> {<|"irrep" -> "E1hpp", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/8/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37},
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
              "g_index" -> 4,
              "g_symbol" -> "C_5",
              "h_index" -> 2,
              "h_symbol" -> "C_5"
            |>,
            <|
              "g_class" -> "sh",
              "g_index" -> 22,
              "g_symbol" -> "sigma_h",
              "h_index" -> 10,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hg",
            "terms" -> {<|"irrep" -> "E1hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "E1hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3hg",
            "terms" -> {<|"irrep" -> "E3hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "E3hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hg",
            "terms" -> {<|"irrep" -> "E5hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "E5hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hg",
            "terms" -> {<|"irrep" -> "E7hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "E7hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hg",
            "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hg",
            "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
            "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E9hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E3hu",
            "terms" -> {<|"irrep" -> "E7hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E7hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "E7hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hu",
            "terms" -> {<|"irrep" -> "E5hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E5hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "E5hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hu",
            "terms" -> {<|"irrep" -> "E3hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "E3hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E9hu",
            "terms" -> {<|"irrep" -> "E1hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E9hu",
            "terms" -> {<|"irrep" -> "E1hp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C5h", "index" -> 2, "order" -> 20, "symbol" -> "2C_5h"|>,
        "transversal" -> {0, 2},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/8/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 18, 19, 16, 17, 14, 15, 12, 13, 11, 10, 8, 9, 6, 7, 4, 5, 2, 3, 20, 21, 23, 22, 38, 39, 36, 37, 34, 35, 32, 33, 30, 31, 28, 29, 26, 27, 24, 25},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C109",
                "g_index" -> 18,
                "g_symbol" -> "C_10^9",
                "h_index" -> 2,
                "h_symbol" -> "C_10"
              |>,
              <|
                "g_class" -> "i",
                "g_index" -> 20,
                "g_symbol" -> "i",
                "h_index" -> 20,
                "h_symbol" -> "i"
              |>
            },
            "subduction" -> {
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
                "irrep" -> "1E1hg",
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
                "irrep" -> "2E1hg",
                "terms" -> {<|"irrep" -> "1E1hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hg",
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
                "irrep" -> "2E3hg",
                "terms" -> {<|"irrep" -> "1E3hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hg",
                "terms" -> {<|"irrep" -> "2E5hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hg",
                "terms" -> {<|"irrep" -> "1E5hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E7hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hg",
                "terms" -> {<|"irrep" -> "2E7hg", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E7hg",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hg",
                "terms" -> {<|"irrep" -> "1E7hg", "multiplicity" -> 1|>}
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
                    "irrep" -> "2E1hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E1hu",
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
                "irrep" -> "2E1hu",
                "terms" -> {<|"irrep" -> "1E1hu", "multiplicity" -> 1|>}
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
                "irrep" -> "1E3hu",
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
                "irrep" -> "2E3hu",
                "terms" -> {<|"irrep" -> "1E3hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E5hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E5hu",
                "terms" -> {<|"irrep" -> "2E5hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E5hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E5hu",
                "terms" -> {<|"irrep" -> "1E5hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "2E7hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "1E7hu",
                "terms" -> {<|"irrep" -> "2E7hu", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "1E7hu",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "2E7hu",
                "terms" -> {<|"irrep" -> "1E7hu", "multiplicity" -> 1|>}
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
            "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/9/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
        "id" -> "n15",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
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
              "g_class" -> "i",
              "g_index" -> 20,
              "g_symbol" -> "i",
              "h_index" -> 20,
              "h_symbol" -> "i"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 40,
        "subduction" -> {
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
            "irrep" -> "1E1hg",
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
            "irrep" -> "2E1hg",
            "terms" -> {<|"irrep" -> "2E1hg", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hg",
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
            "irrep" -> "2E3hg",
            "terms" -> {<|"irrep" -> "2E3hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hg",
            "terms" -> {<|"irrep" -> "1E5hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hg",
            "terms" -> {<|"irrep" -> "2E5hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hg",
            "terms" -> {<|"irrep" -> "1E7hg", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E7hg",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hg",
            "terms" -> {<|"irrep" -> "2E7hg", "multiplicity" -> 1|>}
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
                "irrep" -> "1E1hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E1hu",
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
            "irrep" -> "2E1hu",
            "terms" -> {<|"irrep" -> "2E1hu", "multiplicity" -> 1|>}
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
            "irrep" -> "1E3hu",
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
            "irrep" -> "2E3hu",
            "terms" -> {<|"irrep" -> "2E3hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E5hu",
            "terms" -> {<|"irrep" -> "1E5hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E5hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E5hu",
            "terms" -> {<|"irrep" -> "2E5hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "1E7hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "1E7hu",
            "terms" -> {<|"irrep" -> "1E7hu", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "2E7hu",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "2E7hu",
            "terms" -> {<|"irrep" -> "2E7hu", "multiplicity" -> 1|>}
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
        "subgroup" -> <|"double_class" -> "2C10h", "index" -> 1, "order" -> 40, "symbol" -> "2C_10h"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/C10h#/subduction_embeddings/embeddings/9/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 11
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2C_10h/standard"|>,
    "integer_J" -> "rotation/C10h#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "1E1hg" -> 2,
          "1E1hu" -> 0,
          "1E3hg" -> 2,
          "1E3hu" -> 0,
          "1E5hg" -> 2,
          "1E5hu" -> 0,
          "1E7hg" -> 2,
          "1E7hu" -> 0,
          "1E9hg" -> 2,
          "1E9hu" -> 0,
          "2E1hg" -> 2,
          "2E1hu" -> 0,
          "2E3hg" -> 2,
          "2E3hu" -> 0,
          "2E5hg" -> 2,
          "2E5hu" -> 0,
          "2E7hg" -> 2,
          "2E7hu" -> 0,
          "2E9hg" -> 2,
          "2E9hu" -> 0
        |>,
        "residues" -> {
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 0,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 0,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 2,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 2,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 2,
            "1E1hu" -> 0,
            "1E3hg" -> 2,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 2,
            "2E1hu" -> 0,
            "2E3hg" -> 2,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>
        },
        "table" -> {
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 0,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 0,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 1,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 1,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 1,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 1,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 1,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 1,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 1,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 1,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 1,
            "1E1hu" -> 0,
            "1E3hg" -> 2,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 1,
            "2E1hu" -> 0,
            "2E3hg" -> 2,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 2,
            "1E1hu" -> 0,
            "1E3hg" -> 2,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 2,
            "2E1hu" -> 0,
            "2E3hg" -> 2,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 2,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 2,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 2,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 2,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 3,
            "1E5hu" -> 0,
            "1E7hg" -> 2,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 3,
            "2E5hu" -> 0,
            "2E7hg" -> 2,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 3,
            "1E5hu" -> 0,
            "1E7hg" -> 3,
            "1E7hu" -> 0,
            "1E9hg" -> 2,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 3,
            "2E5hu" -> 0,
            "2E7hg" -> 3,
            "2E7hu" -> 0,
            "2E9hg" -> 2,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 3,
            "1E5hu" -> 0,
            "1E7hg" -> 3,
            "1E7hu" -> 0,
            "1E9hg" -> 3,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 3,
            "2E5hu" -> 0,
            "2E7hg" -> 3,
            "2E7hu" -> 0,
            "2E9hg" -> 3,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 3,
            "1E5hu" -> 0,
            "1E7hg" -> 3,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 3,
            "2E5hu" -> 0,
            "2E7hg" -> 3,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 3,
            "1E5hu" -> 0,
            "1E7hg" -> 4,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 3,
            "2E5hu" -> 0,
            "2E7hg" -> 4,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 3,
            "1E3hu" -> 0,
            "1E5hg" -> 4,
            "1E5hu" -> 0,
            "1E7hg" -> 4,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 3,
            "2E3hu" -> 0,
            "2E5hg" -> 4,
            "2E5hu" -> 0,
            "2E7hg" -> 4,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 3,
            "1E1hu" -> 0,
            "1E3hg" -> 4,
            "1E3hu" -> 0,
            "1E5hg" -> 4,
            "1E5hu" -> 0,
            "1E7hg" -> 4,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 3,
            "2E1hu" -> 0,
            "2E3hg" -> 4,
            "2E3hu" -> 0,
            "2E5hg" -> 4,
            "2E5hu" -> 0,
            "2E7hg" -> 4,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 4,
            "1E1hu" -> 0,
            "1E3hg" -> 4,
            "1E3hu" -> 0,
            "1E5hg" -> 4,
            "1E5hu" -> 0,
            "1E7hg" -> 4,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 4,
            "2E1hu" -> 0,
            "2E3hg" -> 4,
            "2E3hu" -> 0,
            "2E5hg" -> 4,
            "2E5hu" -> 0,
            "2E7hg" -> 4,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 5,
            "1E1hu" -> 0,
            "1E3hg" -> 4,
            "1E3hu" -> 0,
            "1E5hg" -> 4,
            "1E5hu" -> 0,
            "1E7hg" -> 4,
            "1E7hu" -> 0,
            "1E9hg" -> 4,
            "1E9hu" -> 0,
            "2E1hg" -> 5,
            "2E1hu" -> 0,
            "2E3hg" -> 4,
            "2E3hu" -> 0,
            "2E5hg" -> 4,
            "2E5hu" -> 0,
            "2E7hg" -> 4,
            "2E7hu" -> 0,
            "2E9hg" -> 4,
            "2E9hu" -> 0
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "1E1hg" -> 0,
          "1E1hu" -> 2,
          "1E3hg" -> 0,
          "1E3hu" -> 2,
          "1E5hg" -> 0,
          "1E5hu" -> 2,
          "1E7hg" -> 0,
          "1E7hu" -> 2,
          "1E9hg" -> 0,
          "1E9hu" -> 2,
          "2E1hg" -> 0,
          "2E1hu" -> 2,
          "2E3hg" -> 0,
          "2E3hu" -> 2,
          "2E5hg" -> 0,
          "2E5hu" -> 2,
          "2E7hg" -> 0,
          "2E7hu" -> 2,
          "2E9hg" -> 0,
          "2E9hu" -> 2
        |>,
        "residues" -> {
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 2,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 2,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 2,
            "1E3hg" -> 0,
            "1E3hu" -> 2,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 2,
            "2E3hg" -> 0,
            "2E3hu" -> 2,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>
        },
        "table" -> {
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 0,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 0,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 0,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 0,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 0,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 0,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 0,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 0
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 1,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 1
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 1,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 1,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 1,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 1,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 1,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 1,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 1,
            "1E3hg" -> 0,
            "1E3hu" -> 2,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 1,
            "2E3hg" -> 0,
            "2E3hu" -> 2,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 2,
            "1E3hg" -> 0,
            "1E3hu" -> 2,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 2,
            "2E3hg" -> 0,
            "2E3hu" -> 2,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 2,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 2,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 2,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 2,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 3,
            "1E7hg" -> 0,
            "1E7hu" -> 2,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 3,
            "2E7hg" -> 0,
            "2E7hu" -> 2,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 3,
            "1E7hg" -> 0,
            "1E7hu" -> 3,
            "1E9hg" -> 0,
            "1E9hu" -> 2,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 3,
            "2E7hg" -> 0,
            "2E7hu" -> 3,
            "2E9hg" -> 0,
            "2E9hu" -> 2
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 3,
            "1E7hg" -> 0,
            "1E7hu" -> 3,
            "1E9hg" -> 0,
            "1E9hu" -> 3,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 3,
            "2E7hg" -> 0,
            "2E7hu" -> 3,
            "2E9hg" -> 0,
            "2E9hu" -> 3
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 3,
            "1E7hg" -> 0,
            "1E7hu" -> 3,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 3,
            "2E7hg" -> 0,
            "2E7hu" -> 3,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 3,
            "1E7hg" -> 0,
            "1E7hu" -> 4,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 3,
            "2E7hg" -> 0,
            "2E7hu" -> 4,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 3,
            "1E5hg" -> 0,
            "1E5hu" -> 4,
            "1E7hg" -> 0,
            "1E7hu" -> 4,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 3,
            "2E5hg" -> 0,
            "2E5hu" -> 4,
            "2E7hg" -> 0,
            "2E7hu" -> 4,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 3,
            "1E3hg" -> 0,
            "1E3hu" -> 4,
            "1E5hg" -> 0,
            "1E5hu" -> 4,
            "1E7hg" -> 0,
            "1E7hu" -> 4,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 3,
            "2E3hg" -> 0,
            "2E3hu" -> 4,
            "2E5hg" -> 0,
            "2E5hu" -> 4,
            "2E7hg" -> 0,
            "2E7hu" -> 4,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 4,
            "1E3hg" -> 0,
            "1E3hu" -> 4,
            "1E5hg" -> 0,
            "1E5hu" -> 4,
            "1E7hg" -> 0,
            "1E7hu" -> 4,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 4,
            "2E3hg" -> 0,
            "2E3hu" -> 4,
            "2E5hg" -> 0,
            "2E5hu" -> 4,
            "2E7hg" -> 0,
            "2E7hu" -> 4,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>,
          <|
            "1E1hg" -> 0,
            "1E1hu" -> 5,
            "1E3hg" -> 0,
            "1E3hu" -> 4,
            "1E5hg" -> 0,
            "1E5hu" -> 4,
            "1E7hg" -> 0,
            "1E7hu" -> 4,
            "1E9hg" -> 0,
            "1E9hu" -> 4,
            "2E1hg" -> 0,
            "2E1hu" -> 5,
            "2E3hg" -> 0,
            "2E3hu" -> 4,
            "2E5hg" -> 0,
            "2E5hu" -> 4,
            "2E7hg" -> 0,
            "2E7hu" -> 4,
            "2E9hg" -> 0,
            "2E9hu" -> 4
          |>
        }
      |>
    |>,
    "period" -> 10,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 16,
      "double_classes_by_order" -> <|"1" -> 1, "10" -> 3, "2" -> 3, "20" -> 3, "4" -> 3, "40" -> 1, "5" -> 1, "8" -> 1|>,
      "g_classes" -> 16,
      "g_classes_by_order" -> <|"1" -> 1, "10" -> 3, "2" -> 3, "20" -> 3, "4" -> 3, "40" -> 1, "5" -> 1, "8" -> 1|>,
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
          "upper_elements" -> {0, 20}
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
          "upper_elements" -> {0, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n00",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 5, 8, 12, 17}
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
          "upper_elements" -> {0, 1, 10, 11}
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
          "upper_elements" -> {0, 1, 20, 21}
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
          "upper_elements" -> {0, 1, 22, 23}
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
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17}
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
          "lower_elements" -> {0, 20},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 1, 20, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n02",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 20},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "i"},
          "upper_elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38}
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
          "lower_elements" -> {0, 21},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar i"},
          "upper_elements" -> {0, 1, 20, 21}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n03",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 21},
          "lower_poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
          "lower_symbols" -> {"E", "bar i"},
          "upper_elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39}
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
          "lower_elements" -> {0, 1, 10, 11},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2"},
          "upper_elements" -> {0, 1, 10, 11, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n04",
        "upper" -> "n12",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11},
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
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 20, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>
          },
          "lower_symbols" -> {"E", "bar E", "i", "bar i"},
          "upper_elements" -> {0, 1, 10, 11, 20, 21, 22, 23}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n05",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 20, 21},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>
          },
          "lower_symbols" -> {"E", "bar E", "i", "bar i"},
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n08",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 10, 11, 20, 21, 22, 23}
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
          "lower_elements" -> {0, 1, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37}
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
          "lower_elements" -> {0, 5, 8, 12, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_5", "C_5^2", "C_5^3", "bar C_5^4"},
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17}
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
          "lower_elements" -> {0, 5, 8, 12, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_5", "C_5^2", "C_5^3", "bar C_5^4"},
          "upper_elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38}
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
          "lower_elements" -> {0, 5, 8, 12, 17},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {"E", "bar C_5", "C_5^2", "C_5^3", "bar C_5^4"},
          "upper_elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 5,
        "lower" -> "n08",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 20, 21, 22, 23},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "C_2", "bar C_2", "i", "bar i", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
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
          "lower_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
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
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_5^4",
            "bar C_5^4"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}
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
          "lower_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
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
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_5^4",
            "bar C_5^4"
          },
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39}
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
          "lower_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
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
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_5^4",
            "bar C_5^4"
          },
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37}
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
          "lower_elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar C_5",
            "C_5^2",
            "C_5^3",
            "bar C_5^4",
            "i",
            "S_10",
            "bar S_10^3",
            "bar S_10^7",
            "S_10^9"
          },
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n11",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
          },
          "lower_symbols" -> {
            "E",
            "bar C_5",
            "C_5^2",
            "C_5^3",
            "bar C_5^4",
            "bar i",
            "bar S_10",
            "S_10^3",
            "S_10^7",
            "bar S_10^9"
          },
          "upper_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39}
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
            "C_5",
            "bar C_5",
            "C_10^3",
            "bar C_10^3",
            "C_5^2",
            "bar C_5^2",
            "C_2",
            "bar C_2",
            "C_5^3",
            "bar C_5^3",
            "C_10^7",
            "bar C_10^7",
            "C_5^4",
            "bar C_5^4",
            "C_10^9",
            "bar C_10^9"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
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
          "lower_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39},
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
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_5^4",
            "bar C_5^4",
            "i",
            "bar i",
            "S_10",
            "bar S_10",
            "S_10^3",
            "bar S_10^3",
            "S_10^7",
            "bar S_10^7",
            "S_10^9",
            "bar S_10^9"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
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
          "lower_elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
            "bar E",
            "C_5",
            "bar C_5",
            "C_5^2",
            "bar C_5^2",
            "C_5^3",
            "bar C_5^3",
            "C_5^4",
            "bar C_5^4",
            "sigma_h",
            "bar sigma_h",
            "S_5",
            "bar S_5",
            "S_5^7",
            "bar S_5^7",
            "S_5^3",
            "bar S_5^3",
            "S_5^9",
            "bar S_5^9"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39}
        |>
      |>
    },
    "nodes" -> {
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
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
        "index" -> 40,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 1
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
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
        "index" -> 20,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "S2",
        "double_symbol" -> "C_i",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 20}|>},
          "representative" -> <|
            "class_ids" -> {"E", "i"},
            "elements" -> {0, 20},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "i"}
          |>
        |>,
        "id" -> "n02",
        "index" -> 20,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "S2b",
        "double_symbol" -> "C_ib",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {<|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 21}|>},
          "representative" -> <|
            "class_ids" -> {"E", "bi"},
            "elements" -> {0, 21},
            "poles" -> {<|"kind" -> "none"|>, <|"kind" -> "none"|>},
            "symbols" -> {"E", "bar i"}
          |>
        |>,
        "id" -> "n03",
        "index" -> 20,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C2",
        "double_symbol" -> "2C_2",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 10, 11}|>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE"},
            "elements" -> {0, 1, 10, 11},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2"}
          |>
        |>,
        "id" -> "n04",
        "index" -> 10,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S2",
        "double_symbol" -> "2C_i",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 20, 21}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "bi", "i"},
            "elements" -> {0, 1, 20, 21},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>
            },
            "symbols" -> {"E", "bar E", "i", "bar i"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 10,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 22, 23}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "bsh", "sh"},
            "elements" -> {0, 1, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"}
          |>
        |>,
        "id" -> "n06",
        "index" -> 10,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "C5",
        "double_symbol" -> "C_5",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 5, 8, 12, 17}|>
          },
          "representative" -> <|
            "class_ids" -> {"C52", "C53", "E", "bC5", "bC54"},
            "elements" -> {0, 5, 8, 12, 17},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {"E", "bar C_5", "C_5^2", "C_5^3", "bar C_5^4"}
          |>
        |>,
        "id" -> "n07",
        "index" -> 8,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 5
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C2h",
        "double_symbol" -> "2C_2h",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 20, 21, 22, 23}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bC2", "bE", "bi", "bsh", "i", "sh"},
            "elements" -> {0, 1, 10, 11, 20, 21, 22, 23},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "C_2", "bar C_2", "i", "bar i", "sigma_h", "bar sigma_h"}
          |>
        |>,
        "id" -> "n08",
        "index" -> 5,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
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
              "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C5", "C52", "C53", "C54", "E", "bC5", "bC52", "bC53", "bC54", "bE"},
            "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17},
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
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_5^4",
              "bar C_5^4"
            }
          |>
        |>,
        "id" -> "n09",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 10
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "S10",
        "double_symbol" -> "S_10",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C52", "C53", "E", "S10", "S109", "bC5", "bC54", "bS103", "bS107", "i"},
            "elements" -> {0, 5, 8, 12, 17, 20, 24, 29, 35, 38},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar C_5",
              "C_5^2",
              "C_5^3",
              "bar C_5^4",
              "i",
              "S_10",
              "bar S_10^3",
              "bar S_10^7",
              "S_10^9"
            }
          |>
        |>,
        "id" -> "n10",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 10
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "S10b",
        "double_symbol" -> "S_10b",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C52", "C53", "E", "S103", "S107", "bC5", "bC54", "bS10", "bS109", "bi"},
            "elements" -> {0, 5, 8, 12, 17, 21, 25, 28, 34, 39},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar C_5",
              "C_5^2",
              "C_5^3",
              "bar C_5^4",
              "bar i",
              "bar S_10",
              "S_10^3",
              "S_10^7",
              "bar S_10^9"
            }
          |>
        |>,
        "id" -> "n11",
        "index" -> 4,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 10
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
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
            "class_ids" -> {
              "C10",
              "C103",
              "C107",
              "C109",
              "C2",
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "bC10",
              "bC103",
              "bC107",
              "bC109",
              "bC2",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE"
            },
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
              "C_5",
              "bar C_5",
              "C_10^3",
              "bar C_10^3",
              "C_5^2",
              "bar C_5^2",
              "C_2",
              "bar C_2",
              "C_5^3",
              "bar C_5^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^4",
              "bar C_5^4",
              "C_10^9",
              "bar C_10^9"
            }
          |>
        |>,
        "id" -> "n12",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2S10",
        "double_symbol" -> "2S_10",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39}
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "S10",
              "S103",
              "S107",
              "S109",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE",
              "bS10",
              "bS103",
              "bS107",
              "bS109",
              "bi",
              "i"
            },
            "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 34, 35, 38, 39},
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
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_5^4",
              "bar C_5^4",
              "i",
              "bar i",
              "S_10",
              "bar S_10",
              "S_10^3",
              "bar S_10^3",
              "S_10^7",
              "bar S_10^7",
              "S_10^9",
              "bar S_10^9"
            }
          |>
        |>,
        "id" -> "n13",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C5h",
        "double_symbol" -> "2C_5h",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37}
            |>
          },
          "representative" -> <|
            "class_ids" -> {
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "S5",
              "S53",
              "S57",
              "S59",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE",
              "bS5",
              "bS53",
              "bS57",
              "bS59",
              "bsh",
              "sh"
            },
            "elements" -> {0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23, 26, 27, 30, 31, 32, 33, 36, 37},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
              "bar E",
              "C_5",
              "bar C_5",
              "C_5^2",
              "bar C_5^2",
              "C_5^3",
              "bar C_5^3",
              "C_5^4",
              "bar C_5^4",
              "sigma_h",
              "bar sigma_h",
              "S_5",
              "bar S_5",
              "S_5^7",
              "bar S_5^7",
              "S_5^3",
              "bar S_5^3",
              "S_5^9",
              "bar S_5^9"
            }
          |>
        |>,
        "id" -> "n14",
        "index" -> 2,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 20
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C10h",
        "double_symbol" -> "2C_10h",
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
            "class_ids" -> {
              "C10",
              "C103",
              "C107",
              "C109",
              "C2",
              "C5",
              "C52",
              "C53",
              "C54",
              "E",
              "S10",
              "S103",
              "S107",
              "S109",
              "S5",
              "S53",
              "S57",
              "S59",
              "bC10",
              "bC103",
              "bC107",
              "bC109",
              "bC2",
              "bC5",
              "bC52",
              "bC53",
              "bC54",
              "bE",
              "bS10",
              "bS103",
              "bS107",
              "bS109",
              "bS5",
              "bS53",
              "bS57",
              "bS59",
              "bi",
              "bsh",
              "i",
              "sh"
            },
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
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>
            },
            "symbols" -> {
              "E",
              "bar E",
              "C_10",
              "bar C_10",
              "C_5",
              "bar C_5",
              "C_10^3",
              "bar C_10^3",
              "C_5^2",
              "bar C_5^2",
              "C_2",
              "bar C_2",
              "C_5^3",
              "bar C_5^3",
              "C_10^7",
              "bar C_10^7",
              "C_5^4",
              "bar C_5^4",
              "C_10^9",
              "bar C_10^9",
              "i",
              "bar i",
              "sigma_h",
              "bar sigma_h",
              "S_10",
              "bar S_10",
              "S_5",
              "bar S_5",
              "S_10^3",
              "bar S_10^3",
              "S_5^7",
              "bar S_5^7",
              "S_5^3",
              "bar S_5^3",
              "S_10^7",
              "bar S_10^7",
              "S_5^9",
              "bar S_5^9",
              "S_10^9",
              "bar S_10^9"
            }
          |>
        |>,
        "id" -> "n15",
        "index" -> 1,
        "normal" -> True,
        "normalizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39},
          "node" -> "n15"
        |>,
        "normalizer_order" -> 40,
        "order" -> 40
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
      "level" -> "1E1hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E1hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E3hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E3hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E5hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E5hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E7hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E7hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E9hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E9hg",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E1hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E1hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E3hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E3hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E5hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E5hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E7hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E7hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "1E9hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "2E9hu",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 0, "1,3" -> 22, "2,1" -> 0, "2,2" -> 28, "3,1" -> 22|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 16, "2,2" -> 28, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 10, "1,2" -> 16, "1,3" -> 22, "2,1" -> 16, "2,2" -> 28, "3,1" -> 22|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(1/2)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 10}, "numerator" -> {2, 0, 0, 0, 0, 0, 0, 0, 0, 2}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4}|>
      |>
    |>,
    <|
      "bivariate" -> {
        <|
          "counts" -> <|"1,1" -> 28, "1,2" -> 0, "1,3" -> 74, "2,1" -> 0, "2,2" -> 92, "3,1" -> 74|>,
          "vectors" -> {"polar", "polar"}
        |>,
        <|
          "counts" -> <|"1,1" -> 0, "1,2" -> 0, "1,3" -> 0, "2,1" -> 50, "2,2" -> 92, "3,1" -> 0|>,
          "vectors" -> {"polar", "axial"}
        |>,
        <|
          "counts" -> <|"1,1" -> 28, "1,2" -> 50, "1,3" -> 74, "2,1" -> 50, "2,2" -> 92, "3,1" -> 74|>,
          "vectors" -> {"axial", "axial"}
        |>
      },
      "level" -> "D(3/2)",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 1, 10}, "numerator" -> {4, 2, 2, 0, 0, 0, 0, 2, 2, 4}|>,
        "polar" -> <|"denominator" -> {2, 2, 10}, "numerator" -> {4, 0, 10, 0, 2, 0, 0, 0, 6, 0, 10}|>
      |>
    |>
  }
|>;
