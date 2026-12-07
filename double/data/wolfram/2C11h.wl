(* 2C11h (2C_11h): data/json/2C11h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 44,
    "classes" -> {
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "E",
        "centralizer_order" -> 44,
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
        "centralizer_order" -> 44,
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
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C11",
        "centralizer_order" -> 44,
        "display" -> "C_{11}",
        "element_order" -> 22,
        "id" -> "C11",
        "inverse_class" -> "C1110",
        "label" -> "C_11",
        "power_map" -> "C112",
        "power_maps" -> <|"11" -> "bE", "2" -> "C112"|>,
        "size" -> 1,
        "su2_turn" -> {1, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C11",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}",
        "element_order" -> 11,
        "id" -> "bC11",
        "inverse_class" -> "bC1110",
        "label" -> "bar C_11",
        "power_map" -> "C112",
        "power_maps" -> <|"11" -> "E", "2" -> "C112"|>,
        "size" -> 1,
        "su2_turn" -> {12, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C112",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{2}",
        "element_order" -> 11,
        "id" -> "C112",
        "inverse_class" -> "C119",
        "label" -> "C_11^2",
        "power_map" -> "C114",
        "power_maps" -> <|"11" -> "E", "2" -> "C114"|>,
        "size" -> 1,
        "su2_turn" -> {2, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C112",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{2}",
        "element_order" -> 22,
        "id" -> "bC112",
        "inverse_class" -> "bC119",
        "label" -> "bar C_11^2",
        "power_map" -> "C114",
        "power_maps" -> <|"11" -> "bE", "2" -> "C114"|>,
        "size" -> 1,
        "su2_turn" -> {13, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C113",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{3}",
        "element_order" -> 22,
        "id" -> "C113",
        "inverse_class" -> "C118",
        "label" -> "C_11^3",
        "power_map" -> "bC116",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC116"|>,
        "size" -> 1,
        "su2_turn" -> {3, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C113",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{3}",
        "element_order" -> 11,
        "id" -> "bC113",
        "inverse_class" -> "bC118",
        "label" -> "bar C_11^3",
        "power_map" -> "bC116",
        "power_maps" -> <|"11" -> "E", "2" -> "bC116"|>,
        "size" -> 1,
        "su2_turn" -> {14, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C114",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{4}",
        "element_order" -> 11,
        "id" -> "C114",
        "inverse_class" -> "C117",
        "label" -> "C_11^4",
        "power_map" -> "bC118",
        "power_maps" -> <|"11" -> "E", "2" -> "bC118"|>,
        "size" -> 1,
        "su2_turn" -> {4, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C114",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{4}",
        "element_order" -> 22,
        "id" -> "bC114",
        "inverse_class" -> "bC117",
        "label" -> "bar C_11^4",
        "power_map" -> "bC118",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC118"|>,
        "size" -> 1,
        "su2_turn" -> {15, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C115",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{5}",
        "element_order" -> 22,
        "id" -> "C115",
        "inverse_class" -> "C116",
        "label" -> "C_11^5",
        "power_map" -> "bC1110",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC1110"|>,
        "size" -> 1,
        "su2_turn" -> {5, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C115",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{5}",
        "element_order" -> 11,
        "id" -> "bC115",
        "inverse_class" -> "bC116",
        "label" -> "bar C_11^5",
        "power_map" -> "bC1110",
        "power_maps" -> <|"11" -> "E", "2" -> "bC1110"|>,
        "size" -> 1,
        "su2_turn" -> {16, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C116",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{6}",
        "element_order" -> 22,
        "id" -> "C116",
        "inverse_class" -> "C115",
        "label" -> "C_11^6",
        "power_map" -> "bC11",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC11"|>,
        "size" -> 1,
        "su2_turn" -> {17, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C116",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{6}",
        "element_order" -> 11,
        "id" -> "bC116",
        "inverse_class" -> "bC115",
        "label" -> "bar C_11^6",
        "power_map" -> "bC11",
        "power_maps" -> <|"11" -> "E", "2" -> "bC11"|>,
        "size" -> 1,
        "su2_turn" -> {6, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C117",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{7}",
        "element_order" -> 11,
        "id" -> "C117",
        "inverse_class" -> "C114",
        "label" -> "C_11^7",
        "power_map" -> "bC113",
        "power_maps" -> <|"11" -> "E", "2" -> "bC113"|>,
        "size" -> 1,
        "su2_turn" -> {18, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C117",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{7}",
        "element_order" -> 22,
        "id" -> "bC117",
        "inverse_class" -> "bC114",
        "label" -> "bar C_11^7",
        "power_map" -> "bC113",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC113"|>,
        "size" -> 1,
        "su2_turn" -> {7, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C118",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{8}",
        "element_order" -> 22,
        "id" -> "C118",
        "inverse_class" -> "C113",
        "label" -> "C_11^8",
        "power_map" -> "bC115",
        "power_maps" -> <|"11" -> "bE", "2" -> "bC115"|>,
        "size" -> 1,
        "su2_turn" -> {19, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C118",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{8}",
        "element_order" -> 11,
        "id" -> "bC118",
        "inverse_class" -> "bC113",
        "label" -> "bar C_11^8",
        "power_map" -> "bC115",
        "power_maps" -> <|"11" -> "E", "2" -> "bC115"|>,
        "size" -> 1,
        "su2_turn" -> {8, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C119",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{9}",
        "element_order" -> 11,
        "id" -> "C119",
        "inverse_class" -> "C112",
        "label" -> "C_11^9",
        "power_map" -> "C117",
        "power_maps" -> <|"11" -> "E", "2" -> "C117"|>,
        "size" -> 1,
        "su2_turn" -> {20, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C119",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{9}",
        "element_order" -> 22,
        "id" -> "bC119",
        "inverse_class" -> "bC112",
        "label" -> "bar C_11^9",
        "power_map" -> "C117",
        "power_maps" -> <|"11" -> "bE", "2" -> "C117"|>,
        "size" -> 1,
        "su2_turn" -> {9, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "C1110",
        "centralizer_order" -> 44,
        "display" -> "C_{11}^{10}",
        "element_order" -> 22,
        "id" -> "C1110",
        "inverse_class" -> "C11",
        "label" -> "C_11^10",
        "power_map" -> "C119",
        "power_maps" -> <|"11" -> "bE", "2" -> "C119"|>,
        "size" -> 1,
        "su2_turn" -> {21, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "C1110",
        "centralizer_order" -> 44,
        "display" -> "\\bar{C}_{11}^{10}",
        "element_order" -> 11,
        "id" -> "bC1110",
        "inverse_class" -> "bC11",
        "label" -> "bar C_11^10",
        "power_map" -> "C119",
        "power_maps" -> <|"11" -> "E", "2" -> "C119"|>,
        "size" -> 1,
        "su2_turn" -> {10, 11}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "sh",
        "centralizer_order" -> 44,
        "display" -> "\\sigma_{h}",
        "element_order" -> 4,
        "id" -> "sh",
        "inverse_class" -> "bsh",
        "label" -> "sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"11" -> "bsh", "2" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "sh",
        "centralizer_order" -> 44,
        "display" -> "\\bar{\\sigma}_{h}",
        "element_order" -> 4,
        "id" -> "bsh",
        "inverse_class" -> "sh",
        "label" -> "bar sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"11" -> "sh", "2" -> "bE"|>,
        "size" -> 1,
        "su2_turn" -> {3, 2}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S11",
        "centralizer_order" -> 44,
        "display" -> "S_{11}",
        "element_order" -> 44,
        "id" -> "S11",
        "inverse_class" -> "S1121",
        "label" -> "S_11",
        "power_map" -> "bC112",
        "power_maps" -> <|"11" -> "bsh", "2" -> "bC112"|>,
        "size" -> 1,
        "su2_turn" -> {35, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S11",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}",
        "element_order" -> 44,
        "id" -> "bS11",
        "inverse_class" -> "bS1121",
        "label" -> "bar S_11",
        "power_map" -> "bC112",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC112"|>,
        "size" -> 1,
        "su2_turn" -> {13, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S1113",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{13}",
        "element_order" -> 44,
        "id" -> "S1113",
        "inverse_class" -> "S119",
        "label" -> "S_11^13",
        "power_map" -> "bC114",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC114"|>,
        "size" -> 1,
        "su2_turn" -> {37, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S1113",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{13}",
        "element_order" -> 44,
        "id" -> "bS1113",
        "inverse_class" -> "bS119",
        "label" -> "bar S_11^13",
        "power_map" -> "bC114",
        "power_maps" -> <|"11" -> "bsh", "2" -> "bC114"|>,
        "size" -> 1,
        "su2_turn" -> {15, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S113",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{3}",
        "element_order" -> 44,
        "id" -> "S113",
        "inverse_class" -> "S1119",
        "label" -> "S_11^3",
        "power_map" -> "C116",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C116"|>,
        "size" -> 1,
        "su2_turn" -> {39, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S113",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{3}",
        "element_order" -> 44,
        "id" -> "bS113",
        "inverse_class" -> "bS1119",
        "label" -> "bar S_11^3",
        "power_map" -> "C116",
        "power_maps" -> <|"11" -> "sh", "2" -> "C116"|>,
        "size" -> 1,
        "su2_turn" -> {17, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S1115",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{15}",
        "element_order" -> 44,
        "id" -> "S1115",
        "inverse_class" -> "S117",
        "label" -> "S_11^15",
        "power_map" -> "C118",
        "power_maps" -> <|"11" -> "sh", "2" -> "C118"|>,
        "size" -> 1,
        "su2_turn" -> {41, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S1115",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{15}",
        "element_order" -> 44,
        "id" -> "bS1115",
        "inverse_class" -> "bS117",
        "label" -> "bar S_11^15",
        "power_map" -> "C118",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C118"|>,
        "size" -> 1,
        "su2_turn" -> {19, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S115",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{5}",
        "element_order" -> 44,
        "id" -> "S115",
        "inverse_class" -> "S1117",
        "label" -> "S_11^5",
        "power_map" -> "C1110",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C1110"|>,
        "size" -> 1,
        "su2_turn" -> {43, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S115",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{5}",
        "element_order" -> 44,
        "id" -> "bS115",
        "inverse_class" -> "bS1117",
        "label" -> "bar S_11^5",
        "power_map" -> "C1110",
        "power_maps" -> <|"11" -> "sh", "2" -> "C1110"|>,
        "size" -> 1,
        "su2_turn" -> {21, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S1117",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{17}",
        "element_order" -> 44,
        "id" -> "S1117",
        "inverse_class" -> "S115",
        "label" -> "S_11^17",
        "power_map" -> "C11",
        "power_maps" -> <|"11" -> "sh", "2" -> "C11"|>,
        "size" -> 1,
        "su2_turn" -> {1, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S1117",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{17}",
        "element_order" -> 44,
        "id" -> "bS1117",
        "inverse_class" -> "bS115",
        "label" -> "bar S_11^17",
        "power_map" -> "C11",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C11"|>,
        "size" -> 1,
        "su2_turn" -> {23, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S117",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{7}",
        "element_order" -> 44,
        "id" -> "S117",
        "inverse_class" -> "S1115",
        "label" -> "S_11^7",
        "power_map" -> "C113",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C113"|>,
        "size" -> 1,
        "su2_turn" -> {3, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S117",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{7}",
        "element_order" -> 44,
        "id" -> "bS117",
        "inverse_class" -> "bS1115",
        "label" -> "bar S_11^7",
        "power_map" -> "C113",
        "power_maps" -> <|"11" -> "sh", "2" -> "C113"|>,
        "size" -> 1,
        "su2_turn" -> {25, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S1119",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{19}",
        "element_order" -> 44,
        "id" -> "S1119",
        "inverse_class" -> "S113",
        "label" -> "S_11^19",
        "power_map" -> "C115",
        "power_maps" -> <|"11" -> "sh", "2" -> "C115"|>,
        "size" -> 1,
        "su2_turn" -> {5, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S1119",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{19}",
        "element_order" -> 44,
        "id" -> "bS1119",
        "inverse_class" -> "bS113",
        "label" -> "bar S_11^19",
        "power_map" -> "C115",
        "power_maps" -> <|"11" -> "bsh", "2" -> "C115"|>,
        "size" -> 1,
        "su2_turn" -> {27, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S119",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{9}",
        "element_order" -> 44,
        "id" -> "S119",
        "inverse_class" -> "S1113",
        "label" -> "S_11^9",
        "power_map" -> "bC117",
        "power_maps" -> <|"11" -> "bsh", "2" -> "bC117"|>,
        "size" -> 1,
        "su2_turn" -> {7, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S119",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{9}",
        "element_order" -> 44,
        "id" -> "bS119",
        "inverse_class" -> "bS1113",
        "label" -> "bar S_11^9",
        "power_map" -> "bC117",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC117"|>,
        "size" -> 1,
        "su2_turn" -> {29, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> False,
        "base_class" -> "S1121",
        "centralizer_order" -> 44,
        "display" -> "S_{11}^{21}",
        "element_order" -> 44,
        "id" -> "S1121",
        "inverse_class" -> "S11",
        "label" -> "S_11^21",
        "power_map" -> "bC119",
        "power_maps" -> <|"11" -> "sh", "2" -> "bC119"|>,
        "size" -> 1,
        "su2_turn" -> {9, 22}
      |>,
      <|
        "ambivalent" -> False,
        "bar" -> True,
        "base_class" -> "S1121",
        "centralizer_order" -> 44,
        "display" -> "\\bar{S}_{11}^{21}",
        "element_order" -> 44,
        "id" -> "bS1121",
        "inverse_class" -> "bS11",
        "label" -> "bar S_11^21",
        "power_map" -> "bC119",
        "power_maps" -> <|"11" -> "bsh", "2" -> "bC119"|>,
        "size" -> 1,
        "su2_turn" -> {31, 22}
      |>
    },
    "irreps" -> {
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44]
        },
        "conjugate_of" -> "E1hpp",
        "dim" -> 1,
        "display" -> "E_{1/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E1hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_1/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1/2'",
        "pair_label" -> "E_1/2' E_1/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44]
        },
        "conjugate_of" -> "E3hpp",
        "dim" -> 1,
        "display" -> "E_{3/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E3hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_3/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3/2'",
        "pair_label" -> "E_3/2' E_3/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44]
        },
        "conjugate_of" -> "E5hpp",
        "dim" -> 1,
        "display" -> "E_{5/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E5hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_5/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_5/2'",
        "pair_label" -> "E_5/2' E_5/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44]
        },
        "conjugate_of" -> "E7hpp",
        "dim" -> 1,
        "display" -> "E_{7/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E7hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_7/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_7/2'",
        "pair_label" -> "E_7/2' E_7/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44]
        },
        "conjugate_of" -> "E9hpp",
        "dim" -> 1,
        "display" -> "E_{9/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E9hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_9/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_9/2'",
        "pair_label" -> "E_9/2' E_9/2''",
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
          -1,
          1,
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4]
        },
        "conjugate_of" -> "E11hpp",
        "dim" -> 1,
        "display" -> "E_{11/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E11hp",
        "image" -> "C_4",
        "kernel" -> "n03",
        "label" -> "E_11/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_11/2'",
        "pair_label" -> "E_11/2' E_11/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44]
        },
        "conjugate_of" -> "E13hpp",
        "dim" -> 1,
        "display" -> "E_{13/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E13hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_13/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_13/2'",
        "pair_label" -> "E_13/2' E_13/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44]
        },
        "conjugate_of" -> "E15hpp",
        "dim" -> 1,
        "display" -> "E_{15/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E15hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_15/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_15/2'",
        "pair_label" -> "E_15/2' E_15/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
        },
        "conjugate_of" -> "E17hpp",
        "dim" -> 1,
        "display" -> "E_{17/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E17hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_17/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            }
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_17/2'",
        "pair_label" -> "E_17/2' E_17/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44]
        },
        "conjugate_of" -> "E19hpp",
        "dim" -> 1,
        "display" -> "E_{19/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E19hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_19/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_19/2'",
        "pair_label" -> "E_19/2' E_19/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44]
        },
        "conjugate_of" -> "E21hpp",
        "dim" -> 1,
        "display" -> "E_{21/2}'",
        "frobenius_schur" -> 0,
        "id" -> "E21hp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_21/2'",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_21/2'",
        "pair_label" -> "E_21/2' E_21/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44]
        },
        "conjugate_of" -> "E1hp",
        "dim" -> 1,
        "display" -> "E_{1/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E1hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_1/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_1/2''",
        "pair_label" -> "E_1/2' E_1/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44]
        },
        "conjugate_of" -> "E3hp",
        "dim" -> 1,
        "display" -> "E_{3/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E3hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_3/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_3/2''",
        "pair_label" -> "E_3/2' E_3/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
        },
        "conjugate_of" -> "E5hp",
        "dim" -> 1,
        "display" -> "E_{5/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E5hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_5/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            }
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_5/2''",
        "pair_label" -> "E_5/2' E_5/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44]
        },
        "conjugate_of" -> "E7hp",
        "dim" -> 1,
        "display" -> "E_{7/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E7hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_7/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_7/2''",
        "pair_label" -> "E_7/2' E_7/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 13/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44]
        },
        "conjugate_of" -> "E9hp",
        "dim" -> 1,
        "display" -> "E_{9/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E9hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_9/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_9/2''",
        "pair_label" -> "E_9/2' E_9/2''",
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
          -1,
          1,
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I/4]
        },
        "conjugate_of" -> "E11hp",
        "dim" -> 1,
        "display" -> "E_{11/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E11hpp",
        "image" -> "C_4",
        "kernel" -> "n03",
        "label" -> "E_11/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{1}},
            {{-1}},
            {{-1}},
            {{1}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_11/2''",
        "pair_label" -> "E_11/2' E_11/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44]
        },
        "conjugate_of" -> "E13hp",
        "dim" -> 1,
        "display" -> "E_{13/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E13hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_13/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_13/2''",
        "pair_label" -> "E_13/2' E_13/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 4/11],
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44]
        },
        "conjugate_of" -> "E15hp",
        "dim" -> 1,
        "display" -> "E_{15/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E15hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_15/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_15/2''",
        "pair_label" -> "E_15/2' E_15/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 19/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44]
        },
        "conjugate_of" -> "E17hp",
        "dim" -> 1,
        "display" -> "E_{17/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E17hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_17/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_17/2''",
        "pair_label" -> "E_17/2' E_17/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I/11],
          Exp[2 Pi I/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I 9/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 2/11],
          Exp[2 Pi I 2/11],
          Exp[2 Pi I 6/11],
          -1 Exp[2 Pi I 6/11],
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 3/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 5/44],
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 17/44]
        },
        "conjugate_of" -> "E19hp",
        "dim" -> 1,
        "display" -> "E_{19/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E19hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_19/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{Exp[2 Pi I/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{-1 Exp[2 Pi I 6/11]}},
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {{Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 17/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_19/2''",
        "pair_label" -> "E_19/2' E_19/2''",
        "spinor" -> True
      |>,
      <|
        "bethe" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "bilbao" -> <|"reason" -> "not-in-source", "value" -> Null|>,
        "chi" -> {
          1,
          -1,
          -1 Exp[2 Pi I 6/11],
          Exp[2 Pi I 6/11],
          Exp[2 Pi I/11],
          -1 Exp[2 Pi I/11],
          -1 Exp[2 Pi I 7/11],
          Exp[2 Pi I 7/11],
          Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 2/11],
          -1 Exp[2 Pi I 8/11],
          Exp[2 Pi I 8/11],
          -1 Exp[2 Pi I 3/11],
          Exp[2 Pi I 3/11],
          Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 9/11],
          -1 Exp[2 Pi I 4/11],
          Exp[2 Pi I 4/11],
          (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11]),
          (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11]),
          -1 Exp[2 Pi I 5/11],
          Exp[2 Pi I 5/11],
          -1 Exp[2 Pi I/4],
          Exp[2 Pi I/4],
          Exp[2 Pi I 13/44],
          -1 Exp[2 Pi I 13/44],
          Exp[2 Pi I 15/44],
          -1 Exp[2 Pi I 15/44],
          Exp[2 Pi I 17/44],
          -1 Exp[2 Pi I 17/44],
          Exp[2 Pi I 19/44],
          -1 Exp[2 Pi I 19/44],
          (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44]),
          (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44]),
          -1 Exp[2 Pi I/44],
          Exp[2 Pi I/44],
          -1 Exp[2 Pi I 3/44],
          Exp[2 Pi I 3/44],
          -1 Exp[2 Pi I 5/44],
          Exp[2 Pi I 5/44],
          -1 Exp[2 Pi I 7/44],
          Exp[2 Pi I 7/44],
          -1 Exp[2 Pi I 9/44],
          Exp[2 Pi I 9/44]
        },
        "conjugate_of" -> "E21hp",
        "dim" -> 1,
        "display" -> "E_{21/2}''",
        "frobenius_schur" -> 0,
        "id" -> "E21hpp",
        "image" -> "C_44",
        "kernel" -> "n00",
        "label" -> "E_21/2''",
        "matrices" -> <|
          "by_element" -> {
            {{1}},
            {{-1}},
            {{-1 Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I 6/11]}},
            {{Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I/11]}},
            {{-1 Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 7/11]}},
            {{Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 2/11]}},
            {{-1 Exp[2 Pi I 8/11]}},
            {{Exp[2 Pi I 8/11]}},
            {{-1 Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 3/11]}},
            {{Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 9/11]}},
            {{-1 Exp[2 Pi I 4/11]}},
            {{Exp[2 Pi I 4/11]}},
            {
              {
                (-1 + -1 Exp[2 Pi I/11] + -1 Exp[2 Pi I 2/11] + -1 Exp[2 Pi I 3/11] + -1 Exp[2 Pi I 4/11] + -1 Exp[2 Pi I 5/11] + -1 Exp[2 Pi I 6/11] + -1 Exp[2 Pi I 7/11] + -1 Exp[2 Pi I 8/11] + -1 Exp[2 Pi I 9/11])
              }
            },
            {
              {
                (1 + Exp[2 Pi I/11] + Exp[2 Pi I 2/11] + Exp[2 Pi I 3/11] + Exp[2 Pi I 4/11] + Exp[2 Pi I 5/11] + Exp[2 Pi I 6/11] + Exp[2 Pi I 7/11] + Exp[2 Pi I 8/11] + Exp[2 Pi I 9/11])
              }
            },
            {{-1 Exp[2 Pi I 5/11]}},
            {{Exp[2 Pi I 5/11]}},
            {{-1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 13/44]}},
            {{-1 Exp[2 Pi I 13/44]}},
            {{Exp[2 Pi I 15/44]}},
            {{-1 Exp[2 Pi I 15/44]}},
            {{Exp[2 Pi I 17/44]}},
            {{-1 Exp[2 Pi I 17/44]}},
            {{Exp[2 Pi I 19/44]}},
            {{-1 Exp[2 Pi I 19/44]}},
            {
              {
                (-1 Exp[2 Pi I/44] + Exp[2 Pi I 3/44] + -1 Exp[2 Pi I 5/44] + Exp[2 Pi I 7/44] + -1 Exp[2 Pi I 9/44] + Exp[2 Pi I 11/44] + -1 Exp[2 Pi I 13/44] + Exp[2 Pi I 15/44] + -1 Exp[2 Pi I 17/44] + Exp[2 Pi I 19/44])
              }
            },
            {
              {
                (Exp[2 Pi I/44] + -1 Exp[2 Pi I 3/44] + Exp[2 Pi I 5/44] + -1 Exp[2 Pi I 7/44] + Exp[2 Pi I 9/44] + -1 Exp[2 Pi I 11/44] + Exp[2 Pi I 13/44] + -1 Exp[2 Pi I 15/44] + Exp[2 Pi I 17/44] + -1 Exp[2 Pi I 19/44])
              }
            },
            {{-1 Exp[2 Pi I/44]}},
            {{Exp[2 Pi I/44]}},
            {{-1 Exp[2 Pi I 3/44]}},
            {{Exp[2 Pi I 3/44]}},
            {{-1 Exp[2 Pi I 5/44]}},
            {{Exp[2 Pi I 5/44]}},
            {{-1 Exp[2 Pi I 7/44]}},
            {{Exp[2 Pi I 7/44]}},
            {{-1 Exp[2 Pi I 9/44]}},
            {{Exp[2 Pi I 9/44]}}
          },
          "construction" -> <|"method" -> "linear", "note" -> "D(g) = [chi(g)]"|>,
          "dim" -> 1,
          "unitary" -> True
        |>,
        "mulliken" -> "E_21/2''",
        "pair_label" -> "E_21/2' E_21/2''",
        "spinor" -> True
      |>
    },
    "vector_irreps" -> "rotation/C11h#/character_table/irreps"
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "1E3p",
      "2E3p",
      "1E4p",
      "2E4p",
      "1E5p",
      "2E5p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "1E3pp",
      "2E3pp",
      "1E4pp",
      "2E4pp",
      "1E5pp",
      "2E5pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E11hp",
      "E13hp",
      "E15hp",
      "E17hp",
      "E19hp",
      "E21hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp",
      "E11hpp",
      "E13hpp",
      "E15hpp",
      "E17hpp",
      "E19hpp",
      "E21hpp"
    },
    "kind" -> "table",
    "products" -> {
      <|
        "a" -> "Ap",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "App",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hpp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E11hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E7hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E15hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E3hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E19hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E1hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E21hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E5hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E17hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E9hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "E13hp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E1hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E3hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E5hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E7hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E9hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E11hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E13hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E15hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E17hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E19hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E21hp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2p",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "Ap",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E1hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E3hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E5hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E7hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E9hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E11hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "App",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E13hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E2pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E15hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E4pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hpp",
        "b" -> "E17hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E5pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E17hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hpp",
        "b" -> "E19hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E3pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E19hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "2E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>,
      <|
        "a" -> "E21hpp",
        "b" -> "E21hpp",
        "couplings" -> {
          <|
            "N" -> 1,
            "c" -> "1E1pp",
            "kappa" -> 1,
            "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1, "k" -> 1|>}|>},
            "separation" -> "unique"
          |>
        }
      |>
    },
    "vector_products" -> "rotation/C11h#/clebsch_gordan/products"
  |>,
  "elements" -> <|
    "count" -> 44,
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
        "class_label" -> "C_11",
        "euler_sign" -> 1,
        "index" -> 2,
        "inverse" -> 20,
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
        "class_label" -> "bar C_11",
        "euler_sign" -> -1,
        "index" -> 3,
        "inverse" -> 21,
        "matrix" -> {{Exp[2 Pi I 5/11], 0}, {0, Exp[2 Pi I 6/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {12, 11},
        "symbol" -> "bar C_11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 2,
        "class_id" -> "C112",
        "class_label" -> "C_11^2",
        "euler_sign" -> 1,
        "index" -> 4,
        "inverse" -> 18,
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
        "base" -> 2,
        "class_id" -> "bC112",
        "class_label" -> "bar C_11^2",
        "euler_sign" -> -1,
        "index" -> 5,
        "inverse" -> 19,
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
        "base" -> 3,
        "class_id" -> "C113",
        "class_label" -> "C_11^3",
        "euler_sign" -> 1,
        "index" -> 6,
        "inverse" -> 16,
        "matrix" -> {{-1 Exp[2 Pi I 4/11], 0}, {0, -1 Exp[2 Pi I 7/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {3, 11},
        "symbol" -> "C_11^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 3,
        "class_id" -> "bC113",
        "class_label" -> "bar C_11^3",
        "euler_sign" -> -1,
        "index" -> 7,
        "inverse" -> 17,
        "matrix" -> {{Exp[2 Pi I 4/11], 0}, {0, Exp[2 Pi I 7/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {14, 11},
        "symbol" -> "bar C_11^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 4,
        "class_id" -> "C114",
        "class_label" -> "C_11^4",
        "euler_sign" -> 1,
        "index" -> 8,
        "inverse" -> 14,
        "matrix" -> {{Exp[2 Pi I 9/11], 0}, {0, Exp[2 Pi I 2/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {4, 11},
        "symbol" -> "C_11^4"
      |>,
      <|
        "bar" -> 1,
        "base" -> 4,
        "class_id" -> "bC114",
        "class_label" -> "bar C_11^4",
        "euler_sign" -> -1,
        "index" -> 9,
        "inverse" -> 15,
        "matrix" -> {{-1 Exp[2 Pi I 9/11], 0}, {0, -1 Exp[2 Pi I 2/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {15, 11},
        "symbol" -> "bar C_11^4"
      |>,
      <|
        "bar" -> 0,
        "base" -> 5,
        "class_id" -> "C115",
        "class_label" -> "C_11^5",
        "euler_sign" -> 1,
        "index" -> 10,
        "inverse" -> 12,
        "matrix" -> {{-1 Exp[2 Pi I 3/11], 0}, {0, -1 Exp[2 Pi I 8/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {5, 11},
        "symbol" -> "C_11^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 5,
        "class_id" -> "bC115",
        "class_label" -> "bar C_11^5",
        "euler_sign" -> -1,
        "index" -> 11,
        "inverse" -> 13,
        "matrix" -> {{Exp[2 Pi I 3/11], 0}, {0, Exp[2 Pi I 8/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {16, 11},
        "symbol" -> "bar C_11^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 6,
        "class_id" -> "C116",
        "class_label" -> "C_11^6",
        "euler_sign" -> 1,
        "index" -> 12,
        "inverse" -> 10,
        "matrix" -> {{-1 Exp[2 Pi I 8/11], 0}, {0, -1 Exp[2 Pi I 3/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {17, 11},
        "symbol" -> "C_11^6"
      |>,
      <|
        "bar" -> 1,
        "base" -> 6,
        "class_id" -> "bC116",
        "class_label" -> "bar C_11^6",
        "euler_sign" -> -1,
        "index" -> 13,
        "inverse" -> 11,
        "matrix" -> {{Exp[2 Pi I 8/11], 0}, {0, Exp[2 Pi I 3/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {6, 11},
        "symbol" -> "bar C_11^6"
      |>,
      <|
        "bar" -> 0,
        "base" -> 7,
        "class_id" -> "C117",
        "class_label" -> "C_11^7",
        "euler_sign" -> 1,
        "index" -> 14,
        "inverse" -> 8,
        "matrix" -> {{Exp[2 Pi I 2/11], 0}, {0, Exp[2 Pi I 9/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {18, 11},
        "symbol" -> "C_11^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 7,
        "class_id" -> "bC117",
        "class_label" -> "bar C_11^7",
        "euler_sign" -> -1,
        "index" -> 15,
        "inverse" -> 9,
        "matrix" -> {{-1 Exp[2 Pi I 2/11], 0}, {0, -1 Exp[2 Pi I 9/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {7, 11},
        "symbol" -> "bar C_11^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 8,
        "class_id" -> "C118",
        "class_label" -> "C_11^8",
        "euler_sign" -> 1,
        "index" -> 16,
        "inverse" -> 6,
        "matrix" -> {{-1 Exp[2 Pi I 7/11], 0}, {0, -1 Exp[2 Pi I 4/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {19, 11},
        "symbol" -> "C_11^8"
      |>,
      <|
        "bar" -> 1,
        "base" -> 8,
        "class_id" -> "bC118",
        "class_label" -> "bar C_11^8",
        "euler_sign" -> -1,
        "index" -> 17,
        "inverse" -> 7,
        "matrix" -> {{Exp[2 Pi I 7/11], 0}, {0, Exp[2 Pi I 4/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {8, 11},
        "symbol" -> "bar C_11^8"
      |>,
      <|
        "bar" -> 0,
        "base" -> 9,
        "class_id" -> "C119",
        "class_label" -> "C_11^9",
        "euler_sign" -> 1,
        "index" -> 18,
        "inverse" -> 4,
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
        "base" -> 9,
        "class_id" -> "bC119",
        "class_label" -> "bar C_11^9",
        "euler_sign" -> -1,
        "index" -> 19,
        "inverse" -> 5,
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
        "base" -> 10,
        "class_id" -> "C1110",
        "class_label" -> "C_11^10",
        "euler_sign" -> 1,
        "index" -> 20,
        "inverse" -> 2,
        "matrix" -> {{-1 Exp[2 Pi I 6/11], 0}, {0, -1 Exp[2 Pi I 5/11]}},
        "order" -> 22,
        "parity" -> 1,
        "su2_turn" -> {21, 11},
        "symbol" -> "C_11^10"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "bC1110",
        "class_label" -> "bar C_11^10",
        "euler_sign" -> -1,
        "index" -> 21,
        "inverse" -> 3,
        "matrix" -> {{Exp[2 Pi I 6/11], 0}, {0, Exp[2 Pi I 5/11]}},
        "order" -> 11,
        "parity" -> 1,
        "su2_turn" -> {10, 11},
        "symbol" -> "bar C_11^10"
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
        "class_id" -> "S11",
        "class_label" -> "S_11",
        "euler_sign" -> 1,
        "index" -> 24,
        "inverse" -> 42,
        "matrix" -> {{Exp[2 Pi I 9/44], 0}, {0, -1 Exp[2 Pi I 13/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {35, 22},
        "symbol" -> "S_11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "bS11",
        "class_label" -> "bar S_11",
        "euler_sign" -> -1,
        "index" -> 25,
        "inverse" -> 43,
        "matrix" -> {{-1 Exp[2 Pi I 9/44], 0}, {0, Exp[2 Pi I 13/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {13, 22},
        "symbol" -> "bar S_11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "S1113",
        "class_label" -> "S_11^13",
        "euler_sign" -> 1,
        "index" -> 26,
        "inverse" -> 40,
        "matrix" -> {{Exp[2 Pi I 7/44], 0}, {0, -1 Exp[2 Pi I 15/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {37, 22},
        "symbol" -> "S_11^13"
      |>,
      <|
        "bar" -> 1,
        "base" -> 13,
        "class_id" -> "bS1113",
        "class_label" -> "bar S_11^13",
        "euler_sign" -> -1,
        "index" -> 27,
        "inverse" -> 41,
        "matrix" -> {{-1 Exp[2 Pi I 7/44], 0}, {0, Exp[2 Pi I 15/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {15, 22},
        "symbol" -> "bar S_11^13"
      |>,
      <|
        "bar" -> 0,
        "base" -> 14,
        "class_id" -> "S113",
        "class_label" -> "S_11^3",
        "euler_sign" -> 1,
        "index" -> 28,
        "inverse" -> 38,
        "matrix" -> {{Exp[2 Pi I 5/44], 0}, {0, -1 Exp[2 Pi I 17/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {39, 22},
        "symbol" -> "S_11^3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 14,
        "class_id" -> "bS113",
        "class_label" -> "bar S_11^3",
        "euler_sign" -> -1,
        "index" -> 29,
        "inverse" -> 39,
        "matrix" -> {{-1 Exp[2 Pi I 5/44], 0}, {0, Exp[2 Pi I 17/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {17, 22},
        "symbol" -> "bar S_11^3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 15,
        "class_id" -> "S1115",
        "class_label" -> "S_11^15",
        "euler_sign" -> 1,
        "index" -> 30,
        "inverse" -> 36,
        "matrix" -> {{Exp[2 Pi I 3/44], 0}, {0, -1 Exp[2 Pi I 19/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {41, 22},
        "symbol" -> "S_11^15"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "bS1115",
        "class_label" -> "bar S_11^15",
        "euler_sign" -> -1,
        "index" -> 31,
        "inverse" -> 37,
        "matrix" -> {{-1 Exp[2 Pi I 3/44], 0}, {0, Exp[2 Pi I 19/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {19, 22},
        "symbol" -> "bar S_11^15"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "S115",
        "class_label" -> "S_11^5",
        "euler_sign" -> 1,
        "index" -> 32,
        "inverse" -> 34,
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
        "base" -> 16,
        "class_id" -> "bS115",
        "class_label" -> "bar S_11^5",
        "euler_sign" -> -1,
        "index" -> 33,
        "inverse" -> 35,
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
        "base" -> 17,
        "class_id" -> "S1117",
        "class_label" -> "S_11^17",
        "euler_sign" -> 1,
        "index" -> 34,
        "inverse" -> 32,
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
        "base" -> 17,
        "class_id" -> "bS1117",
        "class_label" -> "bar S_11^17",
        "euler_sign" -> -1,
        "index" -> 35,
        "inverse" -> 33,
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
        "base" -> 18,
        "class_id" -> "S117",
        "class_label" -> "S_11^7",
        "euler_sign" -> 1,
        "index" -> 36,
        "inverse" -> 30,
        "matrix" -> {{-1 Exp[2 Pi I 19/44], 0}, {0, Exp[2 Pi I 3/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {3, 22},
        "symbol" -> "S_11^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "bS117",
        "class_label" -> "bar S_11^7",
        "euler_sign" -> -1,
        "index" -> 37,
        "inverse" -> 31,
        "matrix" -> {{Exp[2 Pi I 19/44], 0}, {0, -1 Exp[2 Pi I 3/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {25, 22},
        "symbol" -> "bar S_11^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "S1119",
        "class_label" -> "S_11^19",
        "euler_sign" -> 1,
        "index" -> 38,
        "inverse" -> 28,
        "matrix" -> {{-1 Exp[2 Pi I 17/44], 0}, {0, Exp[2 Pi I 5/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {5, 22},
        "symbol" -> "S_11^19"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "bS1119",
        "class_label" -> "bar S_11^19",
        "euler_sign" -> -1,
        "index" -> 39,
        "inverse" -> 29,
        "matrix" -> {{Exp[2 Pi I 17/44], 0}, {0, -1 Exp[2 Pi I 5/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {27, 22},
        "symbol" -> "bar S_11^19"
      |>,
      <|
        "bar" -> 0,
        "base" -> 20,
        "class_id" -> "S119",
        "class_label" -> "S_11^9",
        "euler_sign" -> 1,
        "index" -> 40,
        "inverse" -> 26,
        "matrix" -> {{-1 Exp[2 Pi I 15/44], 0}, {0, Exp[2 Pi I 7/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {7, 22},
        "symbol" -> "S_11^9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 20,
        "class_id" -> "bS119",
        "class_label" -> "bar S_11^9",
        "euler_sign" -> -1,
        "index" -> 41,
        "inverse" -> 27,
        "matrix" -> {{Exp[2 Pi I 15/44], 0}, {0, -1 Exp[2 Pi I 7/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {29, 22},
        "symbol" -> "bar S_11^9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 21,
        "class_id" -> "S1121",
        "class_label" -> "S_11^21",
        "euler_sign" -> 1,
        "index" -> 42,
        "inverse" -> 24,
        "matrix" -> {{-1 Exp[2 Pi I 13/44], 0}, {0, Exp[2 Pi I 9/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {9, 22},
        "symbol" -> "S_11^21"
      |>,
      <|
        "bar" -> 1,
        "base" -> 21,
        "class_id" -> "bS1121",
        "class_label" -> "bar S_11^21",
        "euler_sign" -> -1,
        "index" -> 43,
        "inverse" -> 25,
        "matrix" -> {{Exp[2 Pi I 13/44], 0}, {0, -1 Exp[2 Pi I 9/44]}},
        "order" -> 44,
        "parity" -> -1,
        "su2_turn" -> {31, 22},
        "symbol" -> "bar S_11^21"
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
        43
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
        42
      },
      {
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
        13,
        12,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        0,
        1,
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
        12,
        13,
        15,
        14,
        17,
        16,
        19,
        18,
        21,
        20,
        1,
        0,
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
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        13,
        12,
        15,
        14,
        16,
        17,
        18,
        19,
        20,
        21,
        0,
        1,
        2,
        3,
        27,
        26,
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
        22,
        23,
        25,
        24
      },
      {
        5,
        4,
        7,
        6,
        9,
        8,
        11,
        10,
        12,
        13,
        14,
        15,
        17,
        16,
        19,
        18,
        21,
        20,
        1,
        0,
        3,
        2,
        26,
        27,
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
        23,
        22,
        24,
        25
      },
      {
        6,
        7,
        8,
        9,
        10,
        11,
        13,
        12,
        15,
        14,
        17,
        16,
        18,
        19,
        20,
        21,
        0,
        1,
        2,
        3,
        4,
        5,
        29,
        28,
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
        22,
        23,
        25,
        24,
        27,
        26
      },
      {
        7,
        6,
        9,
        8,
        11,
        10,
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
        1,
        0,
        3,
        2,
        5,
        4,
        28,
        29,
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
        23,
        22,
        24,
        25,
        26,
        27
      },
      {
        8,
        9,
        10,
        11,
        13,
        12,
        15,
        14,
        17,
        16,
        19,
        18,
        20,
        21,
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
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
        28
      },
      {
        9,
        8,
        11,
        10,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        21,
        20,
        1,
        0,
        3,
        2,
        5,
        4,
        7,
        6,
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
        29
      },
      {
        10,
        11,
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
        11,
        10,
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
        0,
        1,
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
        1,
        0,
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
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        0,
        1,
        2,
        3,
        5,
        4,
        7,
        6,
        9,
        8,
        11,
        10,
        12,
        13,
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
        15,
        14,
        17,
        16,
        19,
        18,
        21,
        20,
        1,
        0,
        3,
        2,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        13,
        12,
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
        16,
        17,
        18,
        19,
        20,
        21,
        0,
        1,
        2,
        3,
        4,
        5,
        7,
        6,
        9,
        8,
        11,
        10,
        12,
        13,
        14,
        15,
        38,
        39,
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
        34,
        35,
        36,
        37
      },
      {
        17,
        16,
        19,
        18,
        21,
        20,
        1,
        0,
        3,
        2,
        5,
        4,
        6,
        7,
        8,
        9,
        10,
        11,
        13,
        12,
        15,
        14,
        39,
        38,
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
        35,
        34,
        37,
        36
      },
      {
        18,
        19,
        20,
        21,
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        9,
        8,
        11,
        10,
        12,
        13,
        14,
        15,
        16,
        17,
        40,
        41,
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
        34,
        35,
        36,
        37,
        38,
        39
      },
      {
        19,
        18,
        21,
        20,
        1,
        0,
        3,
        2,
        5,
        4,
        7,
        6,
        8,
        9,
        10,
        11,
        13,
        12,
        15,
        14,
        17,
        16,
        41,
        40,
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
        35,
        34,
        37,
        36,
        39,
        38
      },
      {
        20,
        21,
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
        11,
        10,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        42,
        43,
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
        21,
        20,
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
        10,
        11,
        13,
        12,
        15,
        14,
        17,
        16,
        19,
        18,
        43,
        42,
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
        43,
        1,
        0,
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
        13,
        12,
        15,
        14,
        17,
        16,
        19,
        18,
        21,
        20
      },
      {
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
        42,
        0,
        1,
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
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21
      },
      {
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
        2,
        3,
        5,
        4,
        7,
        6,
        9,
        8,
        11,
        10,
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
        0,
        1
      },
      {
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
        22,
        23,
        3,
        2,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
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
        1,
        0
      },
      {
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
        4,
        5,
        7,
        6,
        9,
        8,
        11,
        10,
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
        0,
        1,
        2,
        3
      },
      {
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
        5,
        4,
        6,
        7,
        8,
        9,
        10,
        11,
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
        1,
        0,
        3,
        2
      },
      {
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
        6,
        7,
        9,
        8,
        11,
        10,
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
        0,
        1,
        2,
        3,
        4,
        5
      },
      {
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
        7,
        6,
        8,
        9,
        10,
        11,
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
        1,
        0,
        3,
        2,
        5,
        4
      },
      {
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
        8,
        9,
        11,
        10,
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
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7
      },
      {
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
        9,
        8,
        10,
        11,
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
        1,
        0,
        3,
        2,
        5,
        4,
        7,
        6
      },
      {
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
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9
      },
      {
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
        1,
        0,
        3,
        2,
        5,
        4,
        7,
        6,
        9,
        8
      },
      {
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
        31,
        32,
        33,
        13,
        12,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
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
        11
      },
      {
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
        30,
        33,
        32,
        12,
        13,
        15,
        14,
        17,
        16,
        19,
        18,
        21,
        20,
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
        10
      },
      {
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
        15,
        14,
        16,
        17,
        18,
        19,
        20,
        21,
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
        13,
        12
      },
      {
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
        14,
        15,
        17,
        16,
        19,
        18,
        21,
        20,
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
        12,
        13
      },
      {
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
        17,
        16,
        18,
        19,
        20,
        21,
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
        13,
        12,
        15,
        14
      },
      {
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
        16,
        17,
        19,
        18,
        21,
        20,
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
        12,
        13,
        14,
        15
      },
      {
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
        19,
        18,
        20,
        21,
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
        13,
        12,
        15,
        14,
        17,
        16
      },
      {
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
        18,
        19,
        21,
        20,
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
        12,
        13,
        14,
        15,
        16,
        17
      },
      {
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
        21,
        20,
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
        13,
        12,
        15,
        14,
        17,
        16,
        19,
        18
      },
      {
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
        20,
        21,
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
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19
      }
    }
  |>,
  "fusion" -> <|
    "identity" -> "Ap",
    "irreps" -> {
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "1E3p",
      "2E3p",
      "1E4p",
      "2E4p",
      "1E5p",
      "2E5p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "1E3pp",
      "2E3pp",
      "1E4pp",
      "2E4pp",
      "1E5pp",
      "2E5pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E11hp",
      "E13hp",
      "E15hp",
      "E17hp",
      "E19hp",
      "E21hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp",
      "E11hpp",
      "E13hpp",
      "E15hpp",
      "E17hpp",
      "E19hpp",
      "E21hpp"
    },
    "kind" -> "table",
    "n_irreps" -> 44,
    "products" -> {
      <|
        "a" -> "Ap",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "Ap",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5p",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "App",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E1pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E1pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E2pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E2pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E3pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E3pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E4pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E4pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "1E5pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E1hp",
        "diagonal" -> False,
        "display" -> "E_9/2''",
        "terms" -> {<|"irrep" -> "E9hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "E_13/2''",
        "terms" -> {<|"irrep" -> "E13hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "E_5/2''",
        "terms" -> {<|"irrep" -> "E5hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "E_17/2''",
        "terms" -> {<|"irrep" -> "E17hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "E_1/2''",
        "terms" -> {<|"irrep" -> "E1hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "E_21/2''",
        "terms" -> {<|"irrep" -> "E21hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "E_3/2''",
        "terms" -> {<|"irrep" -> "E3hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "E_19/2''",
        "terms" -> {<|"irrep" -> "E19hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "E_7/2''",
        "terms" -> {<|"irrep" -> "E7hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "E_15/2''",
        "terms" -> {<|"irrep" -> "E15hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "E_11/2''",
        "terms" -> {<|"irrep" -> "E11hpp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "E_11/2'",
        "terms" -> {<|"irrep" -> "E11hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "E_7/2'",
        "terms" -> {<|"irrep" -> "E7hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "E_15/2'",
        "terms" -> {<|"irrep" -> "E15hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "E_3/2'",
        "terms" -> {<|"irrep" -> "E3hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "E_19/2'",
        "terms" -> {<|"irrep" -> "E19hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "E_1/2'",
        "terms" -> {<|"irrep" -> "E1hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "E_21/2'",
        "terms" -> {<|"irrep" -> "E21hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "E_5/2'",
        "terms" -> {<|"irrep" -> "E5hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "E_17/2'",
        "terms" -> {<|"irrep" -> "E17hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "E_9/2'",
        "terms" -> {<|"irrep" -> "E9hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "2E5pp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "E_13/2'",
        "terms" -> {<|"irrep" -> "E13hp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "antisymmetric" -> {},
        "b" -> "E1hp",
        "diagonal" -> True,
        "display" -> "1E_1''",
        "symmetric" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E3hp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "antisymmetric" -> {},
        "b" -> "E3hp",
        "diagonal" -> True,
        "display" -> "2E_3''",
        "symmetric" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E5hp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "antisymmetric" -> {},
        "b" -> "E5hp",
        "diagonal" -> True,
        "display" -> "1E_5''",
        "symmetric" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E7hp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "antisymmetric" -> {},
        "b" -> "E7hp",
        "diagonal" -> True,
        "display" -> "1E_4''",
        "symmetric" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E9hp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "antisymmetric" -> {},
        "b" -> "E9hp",
        "diagonal" -> True,
        "display" -> "2E_2''",
        "symmetric" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E11hp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "antisymmetric" -> {},
        "b" -> "E11hp",
        "diagonal" -> True,
        "display" -> "A''",
        "symmetric" -> {<|"irrep" -> "App", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E13hp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "antisymmetric" -> {},
        "b" -> "E13hp",
        "diagonal" -> True,
        "display" -> "1E_2''",
        "symmetric" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E15hp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "antisymmetric" -> {},
        "b" -> "E15hp",
        "diagonal" -> True,
        "display" -> "2E_4''",
        "symmetric" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E17hp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "antisymmetric" -> {},
        "b" -> "E17hp",
        "diagonal" -> True,
        "display" -> "2E_5''",
        "symmetric" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E19hp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "antisymmetric" -> {},
        "b" -> "E19hp",
        "diagonal" -> True,
        "display" -> "1E_3''",
        "symmetric" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E21hp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "antisymmetric" -> {},
        "b" -> "E21hp",
        "diagonal" -> True,
        "display" -> "2E_1''",
        "symmetric" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E1hpp",
        "diagonal" -> False,
        "display" -> "2E_1'",
        "terms" -> {<|"irrep" -> "2E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_1'",
        "terms" -> {<|"irrep" -> "1E1p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_3'",
        "terms" -> {<|"irrep" -> "2E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_3'",
        "terms" -> {<|"irrep" -> "1E3p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_5'",
        "terms" -> {<|"irrep" -> "2E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_5'",
        "terms" -> {<|"irrep" -> "1E5p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_4'",
        "terms" -> {<|"irrep" -> "1E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_4'",
        "terms" -> {<|"irrep" -> "2E4p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_2'",
        "terms" -> {<|"irrep" -> "1E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_2'",
        "terms" -> {<|"irrep" -> "2E2p", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "A'",
        "terms" -> {<|"irrep" -> "Ap", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "antisymmetric" -> {},
        "b" -> "E1hpp",
        "diagonal" -> True,
        "display" -> "2E_1''",
        "symmetric" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E3hpp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "antisymmetric" -> {},
        "b" -> "E3hpp",
        "diagonal" -> True,
        "display" -> "1E_3''",
        "symmetric" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E5hpp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "antisymmetric" -> {},
        "b" -> "E5hpp",
        "diagonal" -> True,
        "display" -> "2E_5''",
        "symmetric" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E7hpp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "antisymmetric" -> {},
        "b" -> "E7hpp",
        "diagonal" -> True,
        "display" -> "2E_4''",
        "symmetric" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E9hpp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "antisymmetric" -> {},
        "b" -> "E9hpp",
        "diagonal" -> True,
        "display" -> "1E_2''",
        "symmetric" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E11hpp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "A''",
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_2''",
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "antisymmetric" -> {},
        "b" -> "E11hpp",
        "diagonal" -> True,
        "display" -> "A''",
        "symmetric" -> {<|"irrep" -> "App", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "App", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E13hpp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_2''",
        "terms" -> {<|"irrep" -> "1E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_4''",
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hpp",
        "antisymmetric" -> {},
        "b" -> "E13hpp",
        "diagonal" -> True,
        "display" -> "2E_2''",
        "symmetric" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E15hpp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_4''",
        "terms" -> {<|"irrep" -> "2E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_5''",
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hpp",
        "antisymmetric" -> {},
        "b" -> "E15hpp",
        "diagonal" -> True,
        "display" -> "1E_4''",
        "symmetric" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E17hpp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "2E_5''",
        "terms" -> {<|"irrep" -> "2E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_3''",
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hpp",
        "antisymmetric" -> {},
        "b" -> "E17hpp",
        "diagonal" -> True,
        "display" -> "1E_5''",
        "symmetric" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E5pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hpp",
        "b" -> "E19hpp",
        "diagonal" -> False,
        "display" -> "1E_1''",
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "1E_3''",
        "terms" -> {<|"irrep" -> "1E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hpp",
        "antisymmetric" -> {},
        "b" -> "E19hpp",
        "diagonal" -> True,
        "display" -> "2E_3''",
        "symmetric" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "2E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E19hpp",
        "b" -> "E21hpp",
        "diagonal" -> False,
        "display" -> "2E_1''",
        "terms" -> {<|"irrep" -> "2E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E21hpp",
        "antisymmetric" -> {},
        "b" -> "E21hpp",
        "diagonal" -> True,
        "display" -> "1E_1''",
        "symmetric" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>},
        "terms" -> {<|"irrep" -> "1E1pp", "mult" -> 1|>}
      |>
    },
    "vector_products" -> "rotation/C11h#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_44",
    "alternative_names" -> {},
    "altmann_T" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {"C11", "bC112", "C113", "bC114", "C115", "C116", "bC117", "C118", "bC119", "C1110"},
        {"bC11", "C112", "bC113", "C114", "bC115", "bC116", "C117", "bC118", "C119", "bC1110"},
        {"sh", "bsh"},
        {
          "S11",
          "bS11",
          "S1113",
          "bS1113",
          "S113",
          "bS113",
          "S1115",
          "bS1115",
          "S115",
          "bS115",
          "S1117",
          "bS1117",
          "S117",
          "bS117",
          "S1119",
          "bS1119",
          "S119",
          "bS119",
          "S1121",
          "bS1121"
        }
      },
      "induced_class_orbits" -> {
        {"E"},
        {"bE"},
        {"C11", "C1110"},
        {"bC11", "bC1110"},
        {"C112", "C119"},
        {"bC112", "bC119"},
        {"C113", "C118"},
        {"bC113", "bC118"},
        {"C114", "C117"},
        {"bC114", "bC117"},
        {"C115", "C116"},
        {"bC115", "bC116"},
        {"sh", "bsh"},
        {"S11", "S1121"},
        {"bS11", "bS1121"},
        {"S1113", "S119"},
        {"bS1113", "bS119"},
        {"S113", "S1119"},
        {"bS113", "bS1119"},
        {"S1115", "S117"},
        {"bS1115", "bS117"},
        {"S115", "S1117"},
        {"bS115", "bS1117"}
      },
      "induced_irrep_orbits" -> {
        {"Ap"},
        {"1E1p", "2E1p"},
        {"1E2p", "2E2p"},
        {"1E3p", "2E3p"},
        {"1E4p", "2E4p"},
        {"1E5p", "2E5p"},
        {"App"},
        {"1E1pp", "2E1pp"},
        {"1E2pp", "2E2pp"},
        {"1E3pp", "2E3pp"},
        {"1E4pp", "2E4pp"},
        {"1E5pp", "2E5pp"},
        {"E1hp", "E1hpp"},
        {"E3hp", "E3hpp"},
        {"E5hp", "E5hpp"},
        {"E7hp", "E7hpp"},
        {"E9hp", "E9hpp"},
        {"E11hp", "E11hpp"},
        {"E13hp", "E13hpp"},
        {"E15hp", "E15hpp"},
        {"E17hp", "E17hpp"},
        {"E19hp", "E19hpp"},
        {"E21hp", "E21hpp"}
      },
      "induced_order" -> 2,
      "inner_order" -> 1,
      "irrep_orbits" -> {
        {"Ap"},
        {"1E1p", "2E1p", "1E2p", "2E2p", "1E3p", "2E3p", "1E4p", "2E4p", "1E5p", "2E5p"},
        {"App"},
        {"1E1pp", "2E1pp", "1E2pp", "2E2pp", "1E3pp", "2E3pp", "1E4pp", "2E4pp", "1E5pp", "2E5pp"},
        {
          "E1hp",
          "E3hp",
          "E5hp",
          "E7hp",
          "E9hp",
          "E13hp",
          "E15hp",
          "E17hp",
          "E19hp",
          "E21hp",
          "E1hpp",
          "E3hpp",
          "E5hpp",
          "E7hpp",
          "E9hpp",
          "E13hpp",
          "E15hpp",
          "E17hpp",
          "E19hpp",
          "E21hpp"
        },
        {"E11hp", "E11hpp"}
      },
      "order" -> 20,
      "outer_order" -> 20
    |>,
    "center" -> <|
      "double_class" -> "2C11h",
      "index" -> 1,
      "node" -> "n05",
      "order" -> 44,
      "symbol" -> "2C_11h"
    |>,
    "centralizer" -> <|"normalizer_index" -> 2, "symbol" -> "2C_infh"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "C1",
      "index" -> 44,
      "node" -> "n00",
      "order" -> 1,
      "symbol" -> "C_1"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/C11h#",
    "gap_smallgroup_id" -> {44, 2},
    "hermann_mauguin" -> "^d-22",
    "hk" -> <|"H" -> "2C_22", "K" -> "2C_11"|>,
    "normalizer" -> <|
      "index" -> <|"reason" -> "continuous-group", "value" -> Null|>,
      "symbol" -> "2D_infh"
    |>,
    "order" -> 44,
    "product_form" -> <|
      "count" -> <|"direct" -> 1, "semidirect" -> 0|>,
      "decomposable" -> True,
      "direct" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C112", "C114", "C117", "C119", "E", "bC11", "bC1110", "bC113", "bC115", "bC116", "bC118"},
            "class_size" -> 1,
            "double_class" -> "C11",
            "node" -> "n03",
            "order" -> 11,
            "symbol" -> "C_11"
          |>,
          "K" -> <|
            "class_ids" -> {"E", "bE", "bsh", "sh"},
            "class_size" -> 1,
            "double_class" -> "2C1v",
            "node" -> "n02",
            "order" -> 4,
            "symbol" -> "2C_s"
          |>,
          "symbol" -> "C_11 x 2C_s"
        |>
      },
      "semidirect" -> {},
      "su2_subgroup" -> <|
        "double_class" -> "2C11",
        "improper_complements" -> {},
        "index" -> 2,
        "node" -> "n04",
        "symbol" -> "2C_11"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {}, "order" -> 1|>,
    "su2_subgroup" -> "2C_11",
    "symbol" -> "2C_11h",
    "symmetry_number" -> "rotation/C11h#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/C11h#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
        <|"degree" -> 44, "poly" -> <|"0" -> 1|>|>,
        <|"degree" -> 44, "poly" -> <|"44" -> 1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {2, 44},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 44,
      "relation" -> <|
        "degree" -> 88,
        "terms" -> {
          <|"exponents" -> {0, 1, 1}, "value" -> -1|>,
          <|"exponents" -> {44, 0, 0}, "value" -> 1|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 20, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 24, "poly" -> <|"24" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_1'",
          "irrep_id" -> "1E1p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 20, "poly" -> <|"20" -> 1|>|>,
            <|"degree" -> 24, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_1'",
          "irrep_id" -> "2E1p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 4, "poly" -> <|"4" -> 1|>|>,
            <|"degree" -> 40, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_2'",
          "irrep_id" -> "1E2p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 4, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 40, "poly" -> <|"40" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_2'",
          "irrep_id" -> "2E2p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 16, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 28, "poly" -> <|"28" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_3'",
          "irrep_id" -> "1E3p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 16, "poly" -> <|"16" -> 1|>|>,
            <|"degree" -> 28, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_3'",
          "irrep_id" -> "2E3p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 8, "poly" -> <|"8" -> 1|>|>,
            <|"degree" -> 36, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_4'",
          "irrep_id" -> "1E4p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 8, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 36, "poly" -> <|"36" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_4'",
          "irrep_id" -> "2E4p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 12, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 32, "poly" -> <|"32" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_5'",
          "irrep_id" -> "1E5p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 12, "poly" -> <|"12" -> 1|>|>,
            <|"degree" -> 32, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_5'",
          "irrep_id" -> "2E5p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 22, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 22, "poly" -> <|"22" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2}
          |>,
          "irrep" -> "A''",
          "irrep_id" -> "App"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"2" -> 1|>|>,
            <|"degree" -> 42, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_1''",
          "irrep_id" -> "1E1pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 42, "poly" -> <|"42" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_1''",
          "irrep_id" -> "2E1pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 18, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 26, "poly" -> <|"26" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_2''",
          "irrep_id" -> "1E2pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 18, "poly" -> <|"18" -> 1|>|>,
            <|"degree" -> 26, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_2''",
          "irrep_id" -> "2E2pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 6, "poly" -> <|"6" -> 1|>|>,
            <|"degree" -> 38, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_3''",
          "irrep_id" -> "1E3pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 6, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 38, "poly" -> <|"38" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_3''",
          "irrep_id" -> "2E3pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 14, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 30, "poly" -> <|"30" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_4''",
          "irrep_id" -> "1E4pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 14, "poly" -> <|"14" -> 1|>|>,
            <|"degree" -> 30, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_4''",
          "irrep_id" -> "2E4pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 10, "poly" -> <|"10" -> 1|>|>,
            <|"degree" -> 34, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "1E_5''",
          "irrep_id" -> "1E5pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 10, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 34, "poly" -> <|"34" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "2E_5''",
          "irrep_id" -> "2E5pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 1, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 43, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 3, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 41, "poly" -> <|"41" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 5, "poly" -> <|"5" -> 1|>|>,
            <|"degree" -> 39, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 7, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 37, "poly" -> <|"37" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"9" -> 1|>|>,
            <|"degree" -> 35, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 11, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 33, "poly" -> <|"33" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 13, "poly" -> <|"13" -> 1|>|>,
            <|"degree" -> 31, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 15, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 29, "poly" -> <|"29" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 17, "poly" -> <|"17" -> 1|>|>,
            <|"degree" -> 27, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 19, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 25, "poly" -> <|"25" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 21, "poly" -> <|"21" -> 1|>|>,
            <|"degree" -> 23, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "E_21/2'",
          "irrep_id" -> "E21hp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 1, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 43, "poly" -> <|"43" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 3, "poly" -> <|"3" -> 1|>|>,
            <|"degree" -> 41, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 5, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 39, "poly" -> <|"39" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 7, "poly" -> <|"7" -> 1|>|>,
            <|"degree" -> 37, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 9, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 35, "poly" -> <|"35" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 11, "poly" -> <|"11" -> 1|>|>,
            <|"degree" -> 33, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 13, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 31, "poly" -> <|"31" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 15, "poly" -> <|"15" -> 1|>|>,
            <|"degree" -> 29, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 17, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 27, "poly" -> <|"27" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 19, "poly" -> <|"19" -> 1|>|>,
            <|"degree" -> 25, "poly" -> <|"0" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 21, "poly" -> <|"0" -> 1|>|>,
            <|"degree" -> 23, "poly" -> <|"23" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "E_21/2''",
          "irrep_id" -> "E21hpp"
        |>
      },
      "type" -> "A_43"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_21/2'",
          "irrep_id" -> "E21hp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {4}, "numerator" -> {1}|>,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp"
        |>,
        <|
          "dim" -> 1,
          "hilbert_series" -> <|"denominator" -> {44}, "numerator" -> {1}|>,
          "irrep" -> "E_21/2''",
          "irrep_id" -> "E21hpp"
        |>
      },
      "levels" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E1hp", "E1hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E3hp", "E3hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E5hp", "E5hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E7hp", "E7hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E9hp", "E9hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {2, 4}, "numerator" -> {1, 0, 0, 0, 1}|>,
          "kind" -> "complex pair",
          "members" -> {"E11hp", "E11hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E13hp", "E13hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E15hp", "E15hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E17hp", "E17hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E19hp", "E19hpp"}
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {2, 44},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "kind" -> "complex pair",
          "members" -> {"E21hp", "E21hpp"}
        |>
      }
    |>,
    "vector_pairs" -> "rotation/C11h#/invariants/vector_pairs"
  |>,
  "jj_configurations" -> <|
    "levels" -> {
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E1hp", "E1hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E1hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E1hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E3hp", "E3hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E3hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E3hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E5hp", "E5hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E5hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E5hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E7hp", "E7hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E7hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E7hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E9hp", "E9hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E9hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E9hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E11hp", "E11hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E11hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E11hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E13hp", "E13hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E13hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E13hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E15hp", "E15hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E15hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E15hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E17hp", "E17hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E17hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E17hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E19hp", "E19hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E19hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E19hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>,
      <|
        "dim" -> 2,
        "kind" -> "complex pair",
        "members" -> {"E21hp", "E21hpp"},
        "powers" -> {
          <|"n" -> 0, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
          <|
            "n" -> 1,
            "terms" -> {
              <|"irrep" -> "E21hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E21hpp", "multiplicity" -> 1|>
            }
          |>,
          <|"n" -> 2, "terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>
        }
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2C11h.json.gz",
    "levels" -> {
      <|
        "dimension" -> 1,
        "level" -> "E1hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E3hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E5hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E7hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E9hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E11hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E13hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E15hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E17hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E19hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E21hp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E1hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E3hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E5hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E7hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E9hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E11hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E13hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E15hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E17hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E19hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 1,
        "level" -> "E21hpp",
        "operators" -> <|"terms" -> {<|"irrep" -> "Ap", "multiplicity" -> 1|>}|>,
        "properties" -> <|"g_matrix_rank" -> 1, "operator_span" -> 1, "splits_first_order" -> <||>|>,
        "rows" -> <|
          "axial" -> <|"count" -> {0, 1, 0, 1, 0}|>,
          "polar" -> <|"count" -> {1, 0, 1, 0, 1}|>
        |>,
        "series" -> <|
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "D(1/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ap", "multiplicity" -> 2|>,
            <|"irrep" -> "1E1pp", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 4}|>
        |>
      |>,
      <|
        "dimension" -> 4,
        "level" -> "D(3/2)",
        "operators" -> <|
          "terms" -> {
            <|"irrep" -> "Ap", "multiplicity" -> 4|>,
            <|"irrep" -> "1E2p", "multiplicity" -> 2|>,
            <|"irrep" -> "1E1pp", "multiplicity" -> 3|>,
            <|"irrep" -> "1E3pp", "multiplicity" -> 1|>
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
          "axial" -> <|
            "denominator" -> {2, 11},
            "numerator" -> {0, 10, 0, 6, 0, 0, 0, 0, 2, 0, 10, 0, 4}
          |>,
          "polar" -> <|"denominator" -> {2, 11}, "numerator" -> {4, 0, 10, 0, 2, 0, 0, 0, 0, 6, 0, 10}|>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/C11h#/orbifold",
  "schema" -> "point-group-atlas/double/group/1",
  "spin_orbit_levels" -> <|
    "levels" -> {
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A'",
        "orbital_id" -> "Ap",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_1'",
        "orbital_id" -> "1E1p",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_1'",
        "orbital_id" -> "2E1p",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_2'",
        "orbital_id" -> "1E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_2'",
        "orbital_id" -> "2E2p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_3'",
        "orbital_id" -> "1E3p",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_3'",
        "orbital_id" -> "2E3p",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_4'",
        "orbital_id" -> "1E4p",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_4'",
        "orbital_id" -> "2E4p",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_5'",
        "orbital_id" -> "1E5p",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_5'",
        "orbital_id" -> "2E5p",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "A''",
        "orbital_id" -> "App",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_1''",
        "orbital_id" -> "1E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_1''",
        "orbital_id" -> "2E1pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_2''",
        "orbital_id" -> "1E2pp",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "A''", "irrep_id" -> "App", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_2''",
        "orbital_id" -> "2E2pp",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_1''", "irrep_id" -> "1E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_3''",
        "orbital_id" -> "1E3pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "A'", "irrep_id" -> "Ap", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_1''", "irrep_id" -> "2E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_3''",
        "orbital_id" -> "2E3pp",
        "terms" -> {
          <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "1E_1'", "irrep_id" -> "1E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_2''", "irrep_id" -> "1E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_4''",
        "orbital_id" -> "1E4pp",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "2E_1'", "irrep_id" -> "2E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_2''", "irrep_id" -> "2E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_4''",
        "orbital_id" -> "2E4pp",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "1E_2'", "irrep_id" -> "1E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3'", "irrep_id" -> "2E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4'", "irrep_id" -> "1E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5'", "irrep_id" -> "2E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3''", "irrep_id" -> "1E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4''", "irrep_id" -> "2E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5''", "irrep_id" -> "1E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "1E_5''",
        "orbital_id" -> "1E5pp",
        "terms" -> {
          <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "2E_2'", "irrep_id" -> "2E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_3'", "irrep_id" -> "1E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_4'", "irrep_id" -> "2E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_5'", "irrep_id" -> "1E5p", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_3''", "irrep_id" -> "2E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "1E_4''", "irrep_id" -> "1E4pp", "multiplicity" -> 1|>,
          <|"irrep" -> "2E_5''", "irrep_id" -> "2E5pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "2E_5''",
        "orbital_id" -> "2E5pp",
        "terms" -> {
          <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "multiplicity" -> 1|>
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
                "irrep" -> "E_1/2'",
                "irrep_id" -> "E1hp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_1/2''",
                "irrep_id" -> "E1hpp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "s", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A'",
            "orbital_id" -> "Ap"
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
                "irrep" -> "E_19/2'",
                "irrep_id" -> "E19hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2''",
                "irrep_id" -> "E21hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_1'",
            "orbital_id" -> "1E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2'",
                "irrep_id" -> "E21hp",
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
                "irrep" -> "E_19/2''",
                "irrep_id" -> "E19hpp",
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
            "orbital" -> "2E_1'",
            "orbital_id" -> "2E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2'",
                "irrep_id" -> "E21hp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "p_z", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2''",
                "irrep_id" -> "E21hpp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> -1, "function" -> "p_z", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A''",
            "orbital_id" -> "App"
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
                "irrep" -> "E_1/2'",
                "irrep_id" -> "E1hp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_1/2''",
                "irrep_id" -> "E1hpp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "d_z2", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A'",
            "orbital_id" -> "Ap"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_5/2'",
                "irrep_id" -> "E5hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_3/2''",
                "irrep_id" -> "E3hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_2'",
            "orbital_id" -> "1E2p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_3/2'",
                "irrep_id" -> "E3hp",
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
                "irrep" -> "E_5/2''",
                "irrep_id" -> "E5hpp",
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
            "orbital" -> "2E_2'",
            "orbital_id" -> "2E2p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_1/2'",
                "irrep_id" -> "E1hp",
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
                "irrep" -> "E_3/2''",
                "irrep_id" -> "E3hpp",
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
            "orbital" -> "1E_1''",
            "orbital_id" -> "1E1pp"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_3/2'",
                "irrep_id" -> "E3hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_1/2''",
                "irrep_id" -> "E1hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_1''",
            "orbital_id" -> "2E1pp"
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
                "irrep" -> "E_19/2'",
                "irrep_id" -> "E19hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2''",
                "irrep_id" -> "E21hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_1'",
            "orbital_id" -> "1E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2'",
                "irrep_id" -> "E21hp",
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
                "irrep" -> "E_19/2''",
                "irrep_id" -> "E19hpp",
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
            "orbital" -> "2E_1'",
            "orbital_id" -> "2E1p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_15/2'",
                "irrep_id" -> "E15hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_17/2''",
                "irrep_id" -> "E17hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "1E_3'",
            "orbital_id" -> "1E3p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_17/2'",
                "irrep_id" -> "E17hp",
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
                "irrep" -> "E_15/2''",
                "irrep_id" -> "E15hpp",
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
            "orbital" -> "2E_3'",
            "orbital_id" -> "2E3p"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2'",
                "irrep_id" -> "E21hp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> 1, "function" -> "f_z3", "twoMs" -> -1|>}, "mu" -> 1|>
                }
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_21/2''",
                "irrep_id" -> "E21hpp",
                "kappa" -> 1,
                "vectors" -> {
                  <|"components" -> {<|"c" -> -1, "function" -> "f_z3", "twoMs" -> 1|>}, "mu" -> 1|>
                }
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "A''",
            "orbital_id" -> "App"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_19/2'",
                "irrep_id" -> "E19hp",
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
                "irrep" -> "E_17/2''",
                "irrep_id" -> "E17hpp",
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
            "orbital" -> "1E_2''",
            "orbital_id" -> "1E2pp"
          |>,
          <|
            "blocks" -> {
              <|
                "dim" -> 1,
                "irrep" -> "E_17/2'",
                "irrep_id" -> "E17hp",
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
              |>,
              <|
                "dim" -> 1,
                "irrep" -> "E_19/2''",
                "irrep_id" -> "E19hpp",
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
              |>
            },
            "multiplicity" -> 1,
            "orbital" -> "2E_2''",
            "orbital_id" -> "2E2pp"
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
        <|"irrep" -> "E_1/2'", "irrep_id" -> "E1hp", "residues" -> {1}|>,
        <|"irrep" -> "E_3/2'", "irrep_id" -> "E3hp", "residues" -> {24}|>,
        <|"irrep" -> "E_5/2'", "irrep_id" -> "E5hp", "residues" -> {5}|>,
        <|"irrep" -> "E_7/2'", "irrep_id" -> "E7hp", "residues" -> {20}|>,
        <|"irrep" -> "E_9/2'", "irrep_id" -> "E9hp", "residues" -> {9}|>,
        <|"irrep" -> "E_11/2'", "irrep_id" -> "E11hp", "residues" -> {16}|>,
        <|"irrep" -> "E_13/2'", "irrep_id" -> "E13hp", "residues" -> {13}|>,
        <|"irrep" -> "E_15/2'", "irrep_id" -> "E15hp", "residues" -> {12}|>,
        <|"irrep" -> "E_17/2'", "irrep_id" -> "E17hp", "residues" -> {17}|>,
        <|"irrep" -> "E_19/2'", "irrep_id" -> "E19hp", "residues" -> {8, 25}|>,
        <|"irrep" -> "E_21/2'", "irrep_id" -> "E21hp", "residues" -> {4, 21}|>,
        <|"irrep" -> "E_1/2''", "irrep_id" -> "E1hpp", "residues" -> {26}|>,
        <|"irrep" -> "E_3/2''", "irrep_id" -> "E3hpp", "residues" -> {3}|>,
        <|"irrep" -> "E_5/2''", "irrep_id" -> "E5hpp", "residues" -> {22}|>,
        <|"irrep" -> "E_7/2''", "irrep_id" -> "E7hpp", "residues" -> {7}|>,
        <|"irrep" -> "E_9/2''", "irrep_id" -> "E9hpp", "residues" -> {18}|>,
        <|"irrep" -> "E_11/2''", "irrep_id" -> "E11hpp", "residues" -> {11}|>,
        <|"irrep" -> "E_13/2''", "irrep_id" -> "E13hpp", "residues" -> {14}|>,
        <|"irrep" -> "E_15/2''", "irrep_id" -> "E15hpp", "residues" -> {15}|>,
        <|"irrep" -> "E_17/2''", "irrep_id" -> "E17hpp", "residues" -> {10}|>,
        <|"irrep" -> "E_19/2''", "irrep_id" -> "E19hpp", "residues" -> {2, 19}|>,
        <|"irrep" -> "E_21/2''", "irrep_id" -> "E21hpp", "residues" -> {6, 23}|>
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
          "formula" -> "floor(2J/44) + floor((2J+1)/44) + 1",
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp"
        |>,
        <|
          "formula" -> "floor((2J+3)/44) + floor((2J+41)/44)",
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp"
        |>,
        <|
          "formula" -> "floor((2J+5)/44) + floor((2J+39)/44)",
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp"
        |>,
        <|
          "formula" -> "floor((2J+7)/44) + floor((2J+37)/44)",
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp"
        |>,
        <|
          "formula" -> "floor((2J+9)/44) + floor((2J+35)/44)",
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp"
        |>,
        <|"formula" -> "floor((2J+11)/22)", "irrep" -> "E_11/2'", "irrep_id" -> "E11hp"|>,
        <|
          "formula" -> "floor((2J+13)/44) + floor((2J+31)/44)",
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp"
        |>,
        <|
          "formula" -> "floor((2J+15)/44) + floor((2J+29)/44)",
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp"
        |>,
        <|
          "formula" -> "floor((2J+17)/44) + floor((2J+27)/44)",
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp"
        |>,
        <|
          "formula" -> "floor((2J+19)/44) + floor((2J+25)/44)",
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp"
        |>,
        <|
          "formula" -> "floor((2J+21)/44) + floor((2J+23)/44)",
          "irrep" -> "E_21/2'",
          "irrep_id" -> "E21hp"
        |>,
        <|
          "formula" -> "floor(2J/44) + floor((2J+1)/44) + 1",
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp"
        |>,
        <|
          "formula" -> "floor((2J+3)/44) + floor((2J+41)/44)",
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp"
        |>,
        <|
          "formula" -> "floor((2J+5)/44) + floor((2J+39)/44)",
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp"
        |>,
        <|
          "formula" -> "floor((2J+7)/44) + floor((2J+37)/44)",
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp"
        |>,
        <|
          "formula" -> "floor((2J+9)/44) + floor((2J+35)/44)",
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp"
        |>,
        <|"formula" -> "floor((2J+11)/22)", "irrep" -> "E_11/2''", "irrep_id" -> "E11hpp"|>,
        <|
          "formula" -> "floor((2J+13)/44) + floor((2J+31)/44)",
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp"
        |>,
        <|
          "formula" -> "floor((2J+15)/44) + floor((2J+29)/44)",
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp"
        |>,
        <|
          "formula" -> "floor((2J+17)/44) + floor((2J+27)/44)",
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp"
        |>,
        <|
          "formula" -> "floor((2J+19)/44) + floor((2J+25)/44)",
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp"
        |>,
        <|
          "formula" -> "floor((2J+21)/44) + floor((2J+23)/44)",
          "irrep" -> "E_21/2''",
          "irrep_id" -> "E21hpp"
        |>
      },
      "parity_label_map" -> <|
        "E_1/2'" -> "E_21/2''",
        "E_1/2''" -> "E_21/2'",
        "E_11/2'" -> "E_11/2''",
        "E_11/2''" -> "E_11/2'",
        "E_13/2'" -> "E_9/2''",
        "E_13/2''" -> "E_9/2'",
        "E_15/2'" -> "E_7/2''",
        "E_15/2''" -> "E_7/2'",
        "E_17/2'" -> "E_5/2''",
        "E_17/2''" -> "E_5/2'",
        "E_19/2'" -> "E_3/2''",
        "E_19/2''" -> "E_3/2'",
        "E_21/2'" -> "E_1/2''",
        "E_21/2''" -> "E_1/2'",
        "E_3/2'" -> "E_19/2''",
        "E_3/2''" -> "E_19/2'",
        "E_5/2'" -> "E_17/2''",
        "E_5/2''" -> "E_17/2'",
        "E_7/2'" -> "E_15/2''",
        "E_7/2''" -> "E_15/2'",
        "E_9/2'" -> "E_13/2''",
        "E_9/2''" -> "E_13/2'"
      |>,
      "parity_rule" -> "D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity",
      "structure_theorem" -> "A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>"
    |>,
    "enumerated" -> <|
      "block_count" -> 132,
      "blocks" -> {
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 1,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 3,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 5,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 7,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 9,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 11,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 13,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 15,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 17,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -19,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 19,
          "twoJ" -> 19,
          "vectors" -> {<|"components" -> {<|"e" -> -1, "twoM" -> 19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 1,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -3,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 5,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -7,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 9,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -11,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 13,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -15,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 17,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -19,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_21/2'",
          "irrep_id" -> "E21hp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 21|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -1,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -1|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 3,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 3|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -5,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -5|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 7,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 7|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -9,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -9|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 11,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 11|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -13,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -13|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 15,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 15|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -17,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -17|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> 19,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> 19|>}, "mu" -> 1|>}
        |>,
        <|
          "dim" -> 1,
          "irrep" -> "E_21/2''",
          "irrep_id" -> "E21hpp",
          "kappa" -> 1,
          "kind" -> "single_ket",
          "seed_twoM" -> -21,
          "twoJ" -> 21,
          "vectors" -> {<|"components" -> {<|"e" -> 1, "twoM" -> -21|>}, "mu" -> 1|>}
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
          "irrep" -> "E_1/2'",
          "irrep_id" -> "E1hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2'",
          "irrep_id" -> "E3hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2'",
          "irrep_id" -> "E5hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_7/2'",
          "irrep_id" -> "E7hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_9/2'",
          "irrep_id" -> "E9hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_11/2'",
          "irrep_id" -> "E11hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_13/2'",
          "irrep_id" -> "E13hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_15/2'",
          "irrep_id" -> "E15hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_17/2'",
          "irrep_id" -> "E17hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_19/2'",
          "irrep_id" -> "E19hp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "E_21/2'",
          "irrep_id" -> "E21hp"
        |>,
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1/2''",
          "irrep_id" -> "E1hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2''",
          "irrep_id" -> "E3hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2''",
          "irrep_id" -> "E5hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_7/2''",
          "irrep_id" -> "E7hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_9/2''",
          "irrep_id" -> "E9hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_11/2''",
          "irrep_id" -> "E11hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_13/2''",
          "irrep_id" -> "E13hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_15/2''",
          "irrep_id" -> "E15hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_17/2''",
          "irrep_id" -> "E17hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_19/2''",
          "irrep_id" -> "E19hpp"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "E_21/2''",
          "irrep_id" -> "E21hpp"
        |>
      }
    |>,
    "integer_J" -> "rotation/C11h#/subduction_basis",
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 4,
    "count" -> 6,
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
        "normalizer_order" -> 44,
        "preimage_node" -> "n01",
        "subgroup" -> <|"double_class" -> "C1", "index" -> 44, "order" -> 1, "symbol" -> "C_1"|>,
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
          43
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
        "normalizer_order" -> 44,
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
            "irrep" -> "E1hp",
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
            "irrep" -> "E3hp",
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
            "irrep" -> "E5hp",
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
            "irrep" -> "E7hp",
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
            "irrep" -> "E9hp",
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
            "irrep" -> "E11hp",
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
            "irrep" -> "E13hp",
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
            "irrep" -> "E15hp",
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
            "irrep" -> "E17hp",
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
            "irrep" -> "E19hp",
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
            "irrep" -> "E21hp",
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
            "irrep" -> "E1hpp",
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
            "irrep" -> "E3hpp",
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
            "irrep" -> "E5hpp",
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
            "irrep" -> "E7hpp",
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
            "irrep" -> "E9hpp",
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
            "irrep" -> "E11hpp",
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
            "irrep" -> "E13hpp",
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
            "irrep" -> "E15hpp",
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
            "irrep" -> "E17hpp",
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
            "irrep" -> "E19hpp",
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
            "irrep" -> "E21hpp",
            "terms" -> {<|"irrep" -> "A1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 22, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42},
        "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/0/subduction"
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
                "irrep" -> "E1hp",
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
                "irrep" -> "E3hp",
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
                "irrep" -> "E5hp",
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
                "irrep" -> "E7hp",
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
                "irrep" -> "E9hp",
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
                "irrep" -> "E11hp",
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
                "irrep" -> "E13hp",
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
                "irrep" -> "E15hp",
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
                "irrep" -> "E17hp",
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
                "irrep" -> "E19hp",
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
                "irrep" -> "E21hp",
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
                "irrep" -> "E1hpp",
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
                "irrep" -> "E3hpp",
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
                "irrep" -> "E5hpp",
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
                "irrep" -> "E7hpp",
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
                "irrep" -> "E9hpp",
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
                "irrep" -> "E11hpp",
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
                "irrep" -> "E13hpp",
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
                "irrep" -> "E15hpp",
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
                "irrep" -> "E17hpp",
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
                "irrep" -> "E19hpp",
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
                "irrep" -> "E21hpp",
                "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/1/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 22, 23},
        "id" -> "n02",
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
        "normalizer_order" -> 44,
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
            "irrep" -> "E1hp",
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
            "irrep" -> "E3hp",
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
            "irrep" -> "E5hp",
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
            "irrep" -> "E7hp",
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
            "irrep" -> "E9hp",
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
            "irrep" -> "E11hp",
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
            "irrep" -> "E13hp",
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
            "irrep" -> "E15hp",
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
            "irrep" -> "E17hp",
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
            "irrep" -> "E19hp",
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
            "irrep" -> "E21hp",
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
            "irrep" -> "E1hpp",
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
            "irrep" -> "E3hpp",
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
            "irrep" -> "E5hpp",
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
            "irrep" -> "E7hpp",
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
            "irrep" -> "E9hpp",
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
            "irrep" -> "E11hpp",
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
            "irrep" -> "E13hpp",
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
            "irrep" -> "E15hpp",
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
            "irrep" -> "E17hpp",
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
            "irrep" -> "E19hpp",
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
            "irrep" -> "E21hpp",
            "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 11, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20},
        "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21},
        "id" -> "n03",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21},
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
        "normalizer_order" -> 44,
        "preimage_node" -> "n04",
        "subgroup" -> <|"double_class" -> "C11", "index" -> 4, "order" -> 11, "symbol" -> "C_11"|>,
        "transversal" -> {0, 1, 22, 23}
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 20, 21, 18, 19, 16, 17, 14, 15, 12, 13, 10, 11, 8, 9, 6, 7, 4, 5, 2, 3},
            "setting" -> {
              <|
                "g_class" -> "bE",
                "g_index" -> 1,
                "g_symbol" -> "bar E",
                "h_index" -> 1,
                "h_symbol" -> "bar E"
              |>,
              <|
                "g_class" -> "C1110",
                "g_index" -> 20,
                "g_symbol" -> "C_11^10",
                "h_index" -> 2,
                "h_symbol" -> "C_11"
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
                "irrep" -> "E1hp",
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
                "irrep" -> "E3hp",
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
                "irrep" -> "E5hp",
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
                "irrep" -> "E7hp",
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
                "irrep" -> "E9hp",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A11h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E11hp",
                "terms" -> {<|"irrep" -> "A11h", "multiplicity" -> 1|>}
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
                "irrep" -> "E13hp",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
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
                "irrep" -> "E15hp",
                "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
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
                "irrep" -> "E17hp",
                "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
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
                "irrep" -> "E19hp",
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
                "irrep" -> "E21hp",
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
                "irrep" -> "E1hpp",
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
                "irrep" -> "E3hpp",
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
                "irrep" -> "E5hpp",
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
                "irrep" -> "E7hpp",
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
                "irrep" -> "E9hpp",
                "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "A11h",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E11hpp",
                "terms" -> {<|"irrep" -> "A11h", "multiplicity" -> 1|>}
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
                "irrep" -> "E13hpp",
                "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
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
                "irrep" -> "E15hpp",
                "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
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
                "irrep" -> "E17hpp",
                "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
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
                "irrep" -> "E19hpp",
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
                "irrep" -> "E21hpp",
                "terms" -> {<|"irrep" -> "2E1h", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/2/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21},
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
        "normalizer_order" -> 44,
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
            "irrep" -> "E1hp",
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
            "irrep" -> "E3hp",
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
            "irrep" -> "E5hp",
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
            "irrep" -> "E7hp",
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
            "irrep" -> "E9hp",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E11hp",
            "terms" -> {<|"irrep" -> "A11h", "multiplicity" -> 1|>}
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
            "irrep" -> "E13hp",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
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
            "irrep" -> "E15hp",
            "terms" -> {<|"irrep" -> "1E7h", "multiplicity" -> 1|>}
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
            "irrep" -> "E17hp",
            "terms" -> {<|"irrep" -> "2E5h", "multiplicity" -> 1|>}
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
            "irrep" -> "E19hp",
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
            "irrep" -> "E21hp",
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
            "irrep" -> "E1hpp",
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
            "irrep" -> "E3hpp",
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
            "irrep" -> "E5hpp",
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
            "irrep" -> "E7hpp",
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
            "irrep" -> "E9hpp",
            "terms" -> {<|"irrep" -> "2E9h", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "A11h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E11hpp",
            "terms" -> {<|"irrep" -> "A11h", "multiplicity" -> 1|>}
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
            "irrep" -> "E13hpp",
            "terms" -> {<|"irrep" -> "1E9h", "multiplicity" -> 1|>}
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
            "irrep" -> "E15hpp",
            "terms" -> {<|"irrep" -> "2E7h", "multiplicity" -> 1|>}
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
            "irrep" -> "E17hpp",
            "terms" -> {<|"irrep" -> "1E5h", "multiplicity" -> 1|>}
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
            "irrep" -> "E19hpp",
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
            "irrep" -> "E21hpp",
            "terms" -> {<|"irrep" -> "1E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C11", "index" -> 2, "order" -> 22, "symbol" -> "2C_11"|>,
        "transversal" -> {0, 22},
        "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {
              0,
              1,
              20,
              21,
              18,
              19,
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
              23,
              22,
              42,
              43,
              40,
              41,
              38,
              39,
              36,
              37,
              34,
              35,
              32,
              33,
              30,
              31,
              28,
              29,
              26,
              27,
              24,
              25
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
                "g_class" -> "C1110",
                "g_index" -> 20,
                "g_symbol" -> "C_11^10",
                "h_index" -> 2,
                "h_symbol" -> "C_11"
              |>,
              <|
                "g_class" -> "bsh",
                "g_index" -> 23,
                "g_symbol" -> "bar sigma_h",
                "h_index" -> 22,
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
                "irrep" -> "E1hp",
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
                "irrep" -> "E3hp",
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
                "irrep" -> "E5hp",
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
                "irrep" -> "E7hp",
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
                "irrep" -> "E9hp",
                "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E11hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E11hp",
                "terms" -> {<|"irrep" -> "E11hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E13hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E13hp",
                "terms" -> {<|"irrep" -> "E13hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E15hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E15hp",
                "terms" -> {<|"irrep" -> "E15hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E17hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E17hp",
                "terms" -> {<|"irrep" -> "E17hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E19hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E19hp",
                "terms" -> {<|"irrep" -> "E19hpp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E21hpp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E21hp",
                "terms" -> {<|"irrep" -> "E21hpp", "multiplicity" -> 1|>}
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
                "irrep" -> "E1hpp",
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
                "irrep" -> "E3hpp",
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
                "irrep" -> "E5hpp",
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
                "irrep" -> "E7hpp",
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
                "irrep" -> "E9hpp",
                "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E11hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E11hpp",
                "terms" -> {<|"irrep" -> "E11hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E13hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E13hpp",
                "terms" -> {<|"irrep" -> "E13hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E15hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E15hpp",
                "terms" -> {<|"irrep" -> "E15hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E17hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E17hpp",
                "terms" -> {<|"irrep" -> "E17hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E19hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E19hpp",
                "terms" -> {<|"irrep" -> "E19hp", "multiplicity" -> 1|>}
              |>,
              <|
                "blocks" -> {
                  <|
                    "N" -> 1,
                    "irrep" -> "E21hp",
                    "kappa" -> 1,
                    "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                    "separation" -> "unique"
                  |>
                },
                "dim" -> 1,
                "irrep" -> "E21hpp",
                "terms" -> {<|"irrep" -> "E21hp", "multiplicity" -> 1|>}
              |>
            },
            "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/3/alternative_settings/0/subduction"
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
          43
        },
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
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
            43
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
              "g_index" -> 22,
              "g_symbol" -> "sigma_h",
              "h_index" -> 22,
              "h_symbol" -> "sigma_h"
            |>
          }
        |>,
        "normal" -> True,
        "normalizer_order" -> 44,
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
            "irrep" -> "E1hp",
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
            "irrep" -> "E3hp",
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
            "irrep" -> "E5hp",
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
            "irrep" -> "E7hp",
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
            "irrep" -> "E9hp",
            "terms" -> {<|"irrep" -> "E9hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E11hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E11hp",
            "terms" -> {<|"irrep" -> "E11hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E13hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E13hp",
            "terms" -> {<|"irrep" -> "E13hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E15hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E15hp",
            "terms" -> {<|"irrep" -> "E15hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E17hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E17hp",
            "terms" -> {<|"irrep" -> "E17hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E19hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E19hp",
            "terms" -> {<|"irrep" -> "E19hp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E21hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E21hp",
            "terms" -> {<|"irrep" -> "E21hp", "multiplicity" -> 1|>}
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
            "irrep" -> "E1hpp",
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
            "irrep" -> "E3hpp",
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
            "irrep" -> "E5hpp",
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
            "irrep" -> "E7hpp",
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
            "irrep" -> "E9hpp",
            "terms" -> {<|"irrep" -> "E9hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E11hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E11hpp",
            "terms" -> {<|"irrep" -> "E11hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E13hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E13hpp",
            "terms" -> {<|"irrep" -> "E13hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E15hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E15hpp",
            "terms" -> {<|"irrep" -> "E15hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E17hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E17hpp",
            "terms" -> {<|"irrep" -> "E17hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E19hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E19hpp",
            "terms" -> {<|"irrep" -> "E19hpp", "multiplicity" -> 1|>}
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E21hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 1,
            "irrep" -> "E21hpp",
            "terms" -> {<|"irrep" -> "E21hpp", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C11h", "index" -> 1, "order" -> 44, "symbol" -> "2C_11h"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/C11h#/subduction_embeddings/embeddings/3/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 4
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2C_11h/standard"|>,
    "integer_J" -> "rotation/C11h#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "E11hp" -> 2,
          "E11hpp" -> 2,
          "E13hp" -> 2,
          "E13hpp" -> 2,
          "E15hp" -> 2,
          "E15hpp" -> 2,
          "E17hp" -> 2,
          "E17hpp" -> 2,
          "E19hp" -> 2,
          "E19hpp" -> 2,
          "E1hp" -> 2,
          "E1hpp" -> 2,
          "E21hp" -> 2,
          "E21hpp" -> 2,
          "E3hp" -> 2,
          "E3hpp" -> 2,
          "E5hp" -> 2,
          "E5hpp" -> 2,
          "E7hp" -> 2,
          "E7hpp" -> 2,
          "E9hp" -> 2,
          "E9hpp" -> 2
        |>,
        "residues" -> {
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>
        },
        "table" -> {
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 0,
            "E21hpp" -> 0,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>
        }
      |>,
      "u" -> <|
        "increment" -> <|
          "E11hp" -> 2,
          "E11hpp" -> 2,
          "E13hp" -> 2,
          "E13hpp" -> 2,
          "E15hp" -> 2,
          "E15hpp" -> 2,
          "E17hp" -> 2,
          "E17hpp" -> 2,
          "E19hp" -> 2,
          "E19hpp" -> 2,
          "E1hp" -> 2,
          "E1hpp" -> 2,
          "E21hp" -> 2,
          "E21hpp" -> 2,
          "E3hp" -> 2,
          "E3hpp" -> 2,
          "E5hp" -> 2,
          "E5hpp" -> 2,
          "E7hp" -> 2,
          "E7hpp" -> 2,
          "E9hp" -> 2,
          "E9hpp" -> 2
        |>,
        "residues" -> {
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 2,
            "E21hpp" -> 2,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>
        },
        "table" -> {
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 0,
            "E19hpp" -> 0,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 0,
            "E17hpp" -> 0,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 0,
            "E15hpp" -> 0,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 0,
            "E13hpp" -> 0,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 0,
            "E11hpp" -> 0,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 0,
            "E9hpp" -> 0
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 0,
            "E7hpp" -> 0,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 0,
            "E5hpp" -> 0,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 0,
            "E3hpp" -> 0,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 0,
            "E1hpp" -> 0,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 1,
            "E1hpp" -> 1,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 1,
            "E3hpp" -> 1,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 1,
            "E5hpp" -> 1,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 1,
            "E7hpp" -> 1,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 1,
            "E9hpp" -> 1
          |>,
          <|
            "E11hp" -> 1,
            "E11hpp" -> 1,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 1,
            "E13hpp" -> 1,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 1,
            "E15hpp" -> 1,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 1,
            "E17hpp" -> 1,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 1,
            "E19hpp" -> 1,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>,
          <|
            "E11hp" -> 2,
            "E11hpp" -> 2,
            "E13hp" -> 2,
            "E13hpp" -> 2,
            "E15hp" -> 2,
            "E15hpp" -> 2,
            "E17hp" -> 2,
            "E17hpp" -> 2,
            "E19hp" -> 2,
            "E19hpp" -> 2,
            "E1hp" -> 2,
            "E1hpp" -> 2,
            "E21hp" -> 1,
            "E21hpp" -> 1,
            "E3hp" -> 2,
            "E3hpp" -> 2,
            "E5hp" -> 2,
            "E5hpp" -> 2,
            "E7hp" -> 2,
            "E7hpp" -> 2,
            "E9hp" -> 2,
            "E9hpp" -> 2
          |>
        }
      |>
    |>,
    "period" -> 22,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 6,
      "double_classes_by_order" -> <|"1" -> 1, "11" -> 1, "2" -> 1, "22" -> 1, "4" -> 1, "44" -> 1|>,
      "g_classes" -> 6,
      "g_classes_by_order" -> <|"1" -> 1, "11" -> 1, "2" -> 1, "22" -> 1, "4" -> 1, "44" -> 1|>,
      "subgroups" -> 6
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
        "upper" -> "n03",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0},
          "lower_poles" -> {<|"kind" -> "none"|>},
          "lower_symbols" -> {"E"},
          "upper_elements" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21}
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
        "index" -> 11,
        "lower" -> "n01",
        "upper" -> "n04",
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
        "index" -> 11,
        "lower" -> "n02",
        "upper" -> "n05",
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
        "upper" -> "n04",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21},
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
            "C_11^2",
            "bar C_11^3",
            "C_11^4",
            "bar C_11^5",
            "bar C_11^6",
            "C_11^7",
            "bar C_11^8",
            "C_11^9",
            "bar C_11^10"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21}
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
            "C_11^2",
            "bar C_11^2",
            "C_11^3",
            "bar C_11^3",
            "C_11^4",
            "bar C_11^4",
            "C_11^5",
            "bar C_11^5",
            "C_11^6",
            "bar C_11^6",
            "C_11^7",
            "bar C_11^7",
            "C_11^8",
            "bar C_11^8",
            "C_11^9",
            "bar C_11^9",
            "C_11^10",
            "bar C_11^10"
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
            43
          },
          "node" -> "n05"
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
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
            43
          },
          "node" -> "n05"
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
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
            43
          },
          "node" -> "n05"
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
        "id" -> "n02",
        "index" -> 11,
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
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
            43
          },
          "node" -> "n05"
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
              "elements" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C112", "C114", "C117", "C119", "E", "bC11", "bC1110", "bC113", "bC115", "bC116", "bC118"},
            "elements" -> {0, 3, 4, 7, 8, 11, 13, 14, 17, 18, 21},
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
              "C_11^2",
              "bar C_11^3",
              "C_11^4",
              "bar C_11^5",
              "bar C_11^6",
              "C_11^7",
              "bar C_11^8",
              "C_11^9",
              "bar C_11^10"
            }
          |>
        |>,
        "id" -> "n03",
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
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
          "node" -> "n05"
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
            "class_ids" -> {
              "C11",
              "C1110",
              "C112",
              "C113",
              "C114",
              "C115",
              "C116",
              "C117",
              "C118",
              "C119",
              "E",
              "bC11",
              "bC1110",
              "bC112",
              "bC113",
              "bC114",
              "bC115",
              "bC116",
              "bC117",
              "bC118",
              "bC119",
              "bE"
            },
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
              "C_11^2",
              "bar C_11^2",
              "C_11^3",
              "bar C_11^3",
              "C_11^4",
              "bar C_11^4",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
              "C_11^7",
              "bar C_11^7",
              "C_11^8",
              "bar C_11^8",
              "C_11^9",
              "bar C_11^9",
              "C_11^10",
              "bar C_11^10"
            }
          |>
        |>,
        "id" -> "n04",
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
        "order" -> 22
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
            43
          },
          "node" -> "n05"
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
            "class_ids" -> {
              "C11",
              "C1110",
              "C112",
              "C113",
              "C114",
              "C115",
              "C116",
              "C117",
              "C118",
              "C119",
              "E",
              "S11",
              "S1113",
              "S1115",
              "S1117",
              "S1119",
              "S1121",
              "S113",
              "S115",
              "S117",
              "S119",
              "bC11",
              "bC1110",
              "bC112",
              "bC113",
              "bC114",
              "bC115",
              "bC116",
              "bC117",
              "bC118",
              "bC119",
              "bE",
              "bS11",
              "bS1113",
              "bS1115",
              "bS1117",
              "bS1119",
              "bS1121",
              "bS113",
              "bS115",
              "bS117",
              "bS119",
              "bsh",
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
              "C_11^2",
              "bar C_11^2",
              "C_11^3",
              "bar C_11^3",
              "C_11^4",
              "bar C_11^4",
              "C_11^5",
              "bar C_11^5",
              "C_11^6",
              "bar C_11^6",
              "C_11^7",
              "bar C_11^7",
              "C_11^8",
              "bar C_11^8",
              "C_11^9",
              "bar C_11^9",
              "C_11^10",
              "bar C_11^10",
              "sigma_h",
              "bar sigma_h",
              "S_11",
              "bar S_11",
              "S_11^13",
              "bar S_11^13",
              "S_11^3",
              "bar S_11^3",
              "S_11^15",
              "bar S_11^15",
              "S_11^5",
              "bar S_11^5",
              "S_11^17",
              "bar S_11^17",
              "S_11^7",
              "bar S_11^7",
              "S_11^19",
              "bar S_11^19",
              "S_11^9",
              "bar S_11^9",
              "S_11^21",
              "bar S_11^21"
            }
          |>
        |>,
        "id" -> "n05",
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
            43
          },
          "node" -> "n05"
        |>,
        "normalizer_order" -> 44,
        "order" -> 44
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
      "level" -> "E1hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E3hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E5hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E7hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E9hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E11hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E13hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E15hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E17hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E19hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E21hp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E1hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E3hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E5hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E7hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E9hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E11hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E13hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E15hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E17hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E19hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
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
      "level" -> "E21hpp",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 22},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>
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
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 4}
        |>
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
        "axial" -> <|
          "denominator" -> {1, 1, 22},
          "numerator" -> {4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4}
        |>,
        "polar" -> <|
          "denominator" -> {2, 2, 11},
          "numerator" -> {4, 0, 10, 0, 2, 0, 0, 0, 0, 6, 0, 10}
        |>
      |>
    |>
  }
|>;
