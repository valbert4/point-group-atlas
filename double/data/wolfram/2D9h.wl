(* 2D9h (2D_9h): data/json/2D9h.json as a Wolfram Language association. *)
(* Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors). *)
o3d = <|
  "character_table" -> <|
    "class_count" -> 21,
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
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "C2",
        "centralizer_order" -> 4,
        "display" -> "18C_{2}",
        "element_order" -> 4,
        "id" -> "C2",
        "inverse_class" -> "C2",
        "label" -> "18C_2",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "C2"|>,
        "size" -> 18,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "sh",
        "centralizer_order" -> 36,
        "display" -> "2\\sigma_{h}",
        "element_order" -> 4,
        "id" -> "sh",
        "inverse_class" -> "sh",
        "label" -> "2sigma_h",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "sh"|>,
        "size" -> 2,
        "su2_turn" -> {1, 2}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S9",
        "centralizer_order" -> 36,
        "display" -> "2S_{9}",
        "element_order" -> 36,
        "id" -> "S9",
        "inverse_class" -> "S9",
        "label" -> "2S_9",
        "power_map" -> "bC92",
        "power_maps" -> <|"2" -> "bC92", "3" -> "bS3"|>,
        "size" -> 2,
        "su2_turn" -> {29, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S9",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{9}",
        "element_order" -> 36,
        "id" -> "bS9",
        "inverse_class" -> "bS9",
        "label" -> "bar 2S_9",
        "power_map" -> "bC92",
        "power_maps" -> <|"2" -> "bC92", "3" -> "S3"|>,
        "size" -> 2,
        "su2_turn" -> {11, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S97",
        "centralizer_order" -> 36,
        "display" -> "2S_{9}^{7}",
        "element_order" -> 36,
        "id" -> "S97",
        "inverse_class" -> "S97",
        "label" -> "2S_9^7",
        "power_map" -> "bC94",
        "power_maps" -> <|"2" -> "bC94", "3" -> "bS3"|>,
        "size" -> 2,
        "su2_turn" -> {5, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S97",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{9}^{7}",
        "element_order" -> 36,
        "id" -> "bS97",
        "inverse_class" -> "bS97",
        "label" -> "bar 2S_9^7",
        "power_map" -> "bC94",
        "power_maps" -> <|"2" -> "bC94", "3" -> "S3"|>,
        "size" -> 2,
        "su2_turn" -> {23, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S3",
        "centralizer_order" -> 36,
        "display" -> "2S_{3}",
        "element_order" -> 12,
        "id" -> "S3",
        "inverse_class" -> "S3",
        "label" -> "2S_3",
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "sh"|>,
        "size" -> 2,
        "su2_turn" -> {11, 6}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S3",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{3}",
        "element_order" -> 12,
        "id" -> "bS3",
        "inverse_class" -> "bS3",
        "label" -> "bar 2S_3",
        "power_map" -> "C3",
        "power_maps" -> <|"2" -> "C3", "3" -> "sh"|>,
        "size" -> 2,
        "su2_turn" -> {5, 6}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "S95",
        "centralizer_order" -> 36,
        "display" -> "2S_{9}^{5}",
        "element_order" -> 36,
        "id" -> "S95",
        "inverse_class" -> "S95",
        "label" -> "2S_9^5",
        "power_map" -> "C9",
        "power_maps" -> <|"2" -> "C9", "3" -> "S3"|>,
        "size" -> 2,
        "su2_turn" -> {1, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> True,
        "base_class" -> "S95",
        "centralizer_order" -> 36,
        "display" -> "2\\bar{S}_{9}^{5}",
        "element_order" -> 36,
        "id" -> "bS95",
        "inverse_class" -> "bS95",
        "label" -> "bar 2S_9^5",
        "power_map" -> "C9",
        "power_maps" -> <|"2" -> "C9", "3" -> "bS3"|>,
        "size" -> 2,
        "su2_turn" -> {19, 18}
      |>,
      <|
        "ambivalent" -> True,
        "bar" -> False,
        "base_class" -> "sv",
        "centralizer_order" -> 4,
        "display" -> "18\\sigma_{v}",
        "element_order" -> 4,
        "id" -> "sv",
        "inverse_class" -> "sv",
        "label" -> "18sigma_v",
        "power_map" -> "bE",
        "power_maps" -> <|"2" -> "bE", "3" -> "sv"|>,
        "size" -> 18,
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
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{1/2}",
        "frobenius_schur" -> -1,
        "id" -> "E1h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_1/2",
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
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}}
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
          1,
          -1,
          -1,
          1,
          -2,
          2,
          -1,
          1,
          0,
          0,
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          0,
          0,
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{3/2}",
        "frobenius_schur" -> -1,
        "id" -> "E3h",
        "image" -> "2D_6",
        "kernel" -> "n02",
        "label" -> "E_3/2",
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
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}}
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
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{5/2}",
        "frobenius_schur" -> -1,
        "id" -> "E5h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_5/2",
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
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}}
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
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{7/2}",
        "frobenius_schur" -> -1,
        "id" -> "E7h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_7/2",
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
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}}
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
        "chi" -> {2, -2, -2, 2, 2, -2, -2, 2, 2, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{9/2}",
        "frobenius_schur" -> -1,
        "id" -> "E9h",
        "image" -> "2D_2",
        "kernel" -> "n08",
        "label" -> "E_9/2",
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
            {{0, -1}, {1, 0}}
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
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{11/2}",
        "frobenius_schur" -> -1,
        "id" -> "E11h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_11/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}}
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
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{13/2}",
        "frobenius_schur" -> -1,
        "id" -> "E13h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_13/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}}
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
          1,
          -1,
          -1,
          1,
          -2,
          2,
          -1,
          1,
          0,
          0,
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          0,
          0,
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{15/2}",
        "frobenius_schur" -> -1,
        "id" -> "E15h",
        "image" -> "2D_6",
        "kernel" -> "n02",
        "label" -> "E_15/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{1, 0}, {0, 1}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1}, {1, 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}}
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
          (-1 Exp[2 Pi I 7/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I 7/36] + -1 Exp[2 Pi I 11/36]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 7/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 7/36]),
          (-2 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]),
          (2 Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]),
          (-1 Exp[2 Pi I/36] + -1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]),
          (Exp[2 Pi I/36] + Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]),
          0
        },
        "conjugate_of" -> Null,
        "dim" -> 2,
        "display" -> "E_{17/2}",
        "frobenius_schur" -> -1,
        "id" -> "E17h",
        "image" -> "2D_18",
        "kernel" -> "n00",
        "label" -> "E_17/2",
        "matrices" -> <|
          "by_element" -> {
            {{1, 0}, {0, 1}},
            {{-1, 0}, {0, -1}},
            {{-1 Exp[2 Pi I 5/9], 0}, {0, -1 Exp[2 Pi I 4/9]}},
            {{Exp[2 Pi I 5/9], 0}, {0, Exp[2 Pi I 4/9]}},
            {{-1 Exp[2 Pi I 4/9], 0}, {0, -1 Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I 4/9], 0}, {0, Exp[2 Pi I 5/9]}},
            {{Exp[2 Pi I/9], 0}, {0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}},
            {{-1 Exp[2 Pi I/9], 0}, {0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}},
            {{(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}, {0, Exp[2 Pi I/9]}},
            {{(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}, {0, -1 Exp[2 Pi I/9]}},
            {{(1 + Exp[2 Pi I/3]), 0}, {0, -1 Exp[2 Pi I/3]}},
            {{(-1 + -1 Exp[2 Pi I/3]), 0}, {0, Exp[2 Pi I/3]}},
            {{-1 Exp[2 Pi I/3], 0}, {0, (1 + Exp[2 Pi I/3])}},
            {{Exp[2 Pi I/3], 0}, {0, (-1 + -1 Exp[2 Pi I/3])}},
            {{Exp[2 Pi I 2/9], 0}, {0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}},
            {{-1 Exp[2 Pi I 2/9], 0}, {0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}},
            {{(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}, {0, Exp[2 Pi I 2/9]}},
            {{(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}, {0, -1 Exp[2 Pi I 2/9]}},
            {{0, Exp[2 Pi I/4]}, {Exp[2 Pi I/4], 0}},
            {{0, -1 Exp[2 Pi I/4]}, {-1 Exp[2 Pi I/4], 0}},
            {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
            {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
            {{0, Exp[2 Pi I 5/36]}, {(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}},
            {{0, -1 Exp[2 Pi I 5/36]}, {(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}},
            {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
            {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
            {{0, Exp[2 Pi I/36]}, {(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}},
            {{0, -1 Exp[2 Pi I/36]}, {(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}},
            {{0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}, {Exp[2 Pi I/36], 0}},
            {{0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}, {-1 Exp[2 Pi I/36], 0}},
            {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
            {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
            {{0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}, {Exp[2 Pi I 5/36], 0}},
            {{0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}, {-1 Exp[2 Pi I 5/36], 0}},
            {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
            {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
            {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
            {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
            {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
            {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
            {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
            {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
            {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
            {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
            {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
            {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
            {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
            {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
            {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
            {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
            {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
            {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
            {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
            {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
            {{0, -1}, {1, 0}},
            {{0, 1}, {-1, 0}},
            {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
            {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
            {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
            {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
            {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
            {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
            {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
            {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
            {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
            {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
            {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
            {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
            {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
            {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
            {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}}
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
      |>
    },
    "vector_irreps" -> "rotation/D9h#/character_table/irreps"
  |>,
  "clebsch_gordan" -> <|
    "irreps" -> {
      "A1p",
      "A2p",
      "E1p",
      "E2p",
      "E3p",
      "E4p",
      "A1pp",
      "A2pp",
      "E1pp",
      "E2pp",
      "E3pp",
      "E4pp",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h"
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
        "a" -> "E1p",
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
        "a" -> "E1p",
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
        "a" -> "E3p",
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
        "a" -> "E3p",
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
        "a" -> "E3p",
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
        "a" -> "E3p",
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
            "c" -> "E11h",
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
        "a" -> "A1pp",
        "b" -> "E1h",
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
        "b" -> "E3h",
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
        "b" -> "E5h",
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
        "b" -> "E7h",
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
        "b" -> "E9h",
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
        "b" -> "E11h",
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
        "b" -> "E13h",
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
        "b" -> "E15h",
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
        "b" -> "E17h",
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
        "b" -> "E3h",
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
        "b" -> "E5h",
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
        "b" -> "E7h",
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
        "b" -> "E9h",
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
        "b" -> "E11h",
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
        "b" -> "E13h",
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
        "b" -> "E15h",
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
        "b" -> "E17h",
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
        "a" -> "E2pp",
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
        "a" -> "E2pp",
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
        "a" -> "E2pp",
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
        "a" -> "E4pp",
        "b" -> "E1h",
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
            "c" -> "E11h",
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
        "a" -> "E4pp",
        "b" -> "E5h",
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
        "b" -> "E7h",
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
        "b" -> "E9h",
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
        "b" -> "E11h",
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
        "b" -> "E13h",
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
        "b" -> "E15h",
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
        "b" -> "E17h",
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
        "b" -> "E13h",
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
        "b" -> "E17h",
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
        "b" -> "E15h",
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
        "b" -> "E7h",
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
        "b" -> "E9h",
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
        "b" -> "E11h",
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
        "b" -> "E13h",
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
        "b" -> "E17h",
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
        "b" -> "E15h",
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
        "a" -> "E15h",
        "b" -> "E17h",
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
    "vector_products" -> "rotation/D9h#/clebsch_gordan/products"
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
        "class_label" -> "18C_2",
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
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_label" -> "18C_2",
        "euler_sign" -> 1,
        "index" -> 20,
        "inverse" -> 21,
        "matrix" -> {{0, -1 Exp[2 Pi I 11/36]}, {-1 Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 10,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
        "euler_sign" -> -1,
        "index" -> 21,
        "inverse" -> 20,
        "matrix" -> {{0, Exp[2 Pi I 11/36]}, {Exp[2 Pi I 7/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 11,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_label" -> "18C_2",
        "euler_sign" -> 1,
        "index" -> 24,
        "inverse" -> 25,
        "matrix" -> {{0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}, {-1 Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 12,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
        "euler_sign" -> -1,
        "index" -> 25,
        "inverse" -> 24,
        "matrix" -> {{0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}, {Exp[2 Pi I/12], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 13,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_label" -> "18C_2",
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
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_label" -> "18C_2",
        "euler_sign" -> -1,
        "index" -> 30,
        "inverse" -> 31,
        "matrix" -> {{0, -1 Exp[2 Pi I/12]}, {(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 15,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
        "euler_sign" -> 1,
        "index" -> 31,
        "inverse" -> 30,
        "matrix" -> {{0, Exp[2 Pi I/12]}, {(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 16,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_id" -> "C2",
        "class_label" -> "18C_2",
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
        "class_label" -> "18C_2",
        "euler_sign" -> -1,
        "index" -> 34,
        "inverse" -> 35,
        "matrix" -> {{0, -1 Exp[2 Pi I 7/36]}, {-1 Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {1, 2},
        "symbol" -> "C_2"
      |>,
      <|
        "bar" -> 1,
        "base" -> 17,
        "class_id" -> "C2",
        "class_label" -> "18C_2",
        "euler_sign" -> 1,
        "index" -> 35,
        "inverse" -> 34,
        "matrix" -> {{0, Exp[2 Pi I 7/36]}, {Exp[2 Pi I 11/36], 0}},
        "order" -> 4,
        "parity" -> 1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar C_2"
      |>,
      <|
        "bar" -> 0,
        "base" -> 18,
        "class_id" -> "sh",
        "class_label" -> "2sigma_h",
        "euler_sign" -> 1,
        "index" -> 36,
        "inverse" -> 37,
        "matrix" -> {{-1 Exp[2 Pi I/4], 0}, {0, Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_h"
      |>,
      <|
        "bar" -> 1,
        "base" -> 18,
        "class_id" -> "sh",
        "class_label" -> "2sigma_h",
        "euler_sign" -> -1,
        "index" -> 37,
        "inverse" -> 36,
        "matrix" -> {{Exp[2 Pi I/4], 0}, {0, -1 Exp[2 Pi I/4]}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_h"
      |>,
      <|
        "bar" -> 0,
        "base" -> 19,
        "class_id" -> "S9",
        "class_label" -> "2S_9",
        "euler_sign" -> 1,
        "index" -> 38,
        "inverse" -> 40,
        "matrix" -> {{Exp[2 Pi I 7/36], 0}, {0, -1 Exp[2 Pi I 11/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {29, 18},
        "symbol" -> "S_9"
      |>,
      <|
        "bar" -> 1,
        "base" -> 19,
        "class_id" -> "bS9",
        "class_label" -> "bar 2S_9",
        "euler_sign" -> -1,
        "index" -> 39,
        "inverse" -> 41,
        "matrix" -> {{-1 Exp[2 Pi I 7/36], 0}, {0, Exp[2 Pi I 11/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {11, 18},
        "symbol" -> "bar S_9"
      |>,
      <|
        "bar" -> 0,
        "base" -> 20,
        "class_id" -> "S9",
        "class_label" -> "2S_9",
        "euler_sign" -> 1,
        "index" -> 40,
        "inverse" -> 38,
        "matrix" -> {{-1 Exp[2 Pi I 11/36], 0}, {0, Exp[2 Pi I 7/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {7, 18},
        "symbol" -> "S_9^17"
      |>,
      <|
        "bar" -> 1,
        "base" -> 20,
        "class_id" -> "bS9",
        "class_label" -> "bar 2S_9",
        "euler_sign" -> -1,
        "index" -> 41,
        "inverse" -> 39,
        "matrix" -> {{Exp[2 Pi I 11/36], 0}, {0, -1 Exp[2 Pi I 7/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {25, 18},
        "symbol" -> "bar S_9^17"
      |>,
      <|
        "bar" -> 0,
        "base" -> 21,
        "class_id" -> "S97",
        "class_label" -> "2S_9^7",
        "euler_sign" -> 1,
        "index" -> 42,
        "inverse" -> 44,
        "matrix" -> {{Exp[2 Pi I 5/36], 0}, {0, (Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36])}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {31, 18},
        "symbol" -> "S_9^11"
      |>,
      <|
        "bar" -> 1,
        "base" -> 21,
        "class_id" -> "bS97",
        "class_label" -> "bar 2S_9^7",
        "euler_sign" -> -1,
        "index" -> 43,
        "inverse" -> 45,
        "matrix" -> {{-1 Exp[2 Pi I 5/36], 0}, {0, (-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36])}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {13, 18},
        "symbol" -> "bar S_9^11"
      |>,
      <|
        "bar" -> 0,
        "base" -> 22,
        "class_id" -> "S97",
        "class_label" -> "2S_9^7",
        "euler_sign" -> 1,
        "index" -> 44,
        "inverse" -> 42,
        "matrix" -> {{(Exp[2 Pi I/36] + -1 Exp[2 Pi I 7/36]), 0}, {0, Exp[2 Pi I 5/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {5, 18},
        "symbol" -> "S_9^7"
      |>,
      <|
        "bar" -> 1,
        "base" -> 22,
        "class_id" -> "bS97",
        "class_label" -> "bar 2S_9^7",
        "euler_sign" -> -1,
        "index" -> 45,
        "inverse" -> 43,
        "matrix" -> {{(-1 Exp[2 Pi I/36] + Exp[2 Pi I 7/36]), 0}, {0, -1 Exp[2 Pi I 5/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {23, 18},
        "symbol" -> "bar S_9^7"
      |>,
      <|
        "bar" -> 0,
        "base" -> 23,
        "class_id" -> "S3",
        "class_label" -> "2S_3",
        "euler_sign" -> 1,
        "index" -> 46,
        "inverse" -> 48,
        "matrix" -> {{Exp[2 Pi I/12], 0}, {0, (Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12])}},
        "order" -> 12,
        "parity" -> -1,
        "su2_turn" -> {11, 6},
        "symbol" -> "S_3"
      |>,
      <|
        "bar" -> 1,
        "base" -> 23,
        "class_id" -> "bS3",
        "class_label" -> "bar 2S_3",
        "euler_sign" -> -1,
        "index" -> 47,
        "inverse" -> 49,
        "matrix" -> {{-1 Exp[2 Pi I/12], 0}, {0, (-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12])}},
        "order" -> 12,
        "parity" -> -1,
        "su2_turn" -> {5, 6},
        "symbol" -> "bar S_3"
      |>,
      <|
        "bar" -> 0,
        "base" -> 24,
        "class_id" -> "S3",
        "class_label" -> "2S_3",
        "euler_sign" -> 1,
        "index" -> 48,
        "inverse" -> 46,
        "matrix" -> {{(Exp[2 Pi I/12] + -1 Exp[2 Pi I 3/12]), 0}, {0, Exp[2 Pi I/12]}},
        "order" -> 12,
        "parity" -> -1,
        "su2_turn" -> {1, 6},
        "symbol" -> "S_3^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 24,
        "class_id" -> "bS3",
        "class_label" -> "bar 2S_3",
        "euler_sign" -> -1,
        "index" -> 49,
        "inverse" -> 47,
        "matrix" -> {{(-1 Exp[2 Pi I/12] + Exp[2 Pi I 3/12]), 0}, {0, -1 Exp[2 Pi I/12]}},
        "order" -> 12,
        "parity" -> -1,
        "su2_turn" -> {7, 6},
        "symbol" -> "bar S_3^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 25,
        "class_id" -> "S95",
        "class_label" -> "2S_9^5",
        "euler_sign" -> 1,
        "index" -> 50,
        "inverse" -> 52,
        "matrix" -> {{Exp[2 Pi I/36], 0}, {0, (Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36])}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {35, 18},
        "symbol" -> "S_9^13"
      |>,
      <|
        "bar" -> 1,
        "base" -> 25,
        "class_id" -> "bS95",
        "class_label" -> "bar 2S_9^5",
        "euler_sign" -> -1,
        "index" -> 51,
        "inverse" -> 53,
        "matrix" -> {{-1 Exp[2 Pi I/36], 0}, {0, (-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36])}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {17, 18},
        "symbol" -> "bar S_9^13"
      |>,
      <|
        "bar" -> 0,
        "base" -> 26,
        "class_id" -> "S95",
        "class_label" -> "2S_9^5",
        "euler_sign" -> 1,
        "index" -> 52,
        "inverse" -> 50,
        "matrix" -> {{(Exp[2 Pi I 5/36] + -1 Exp[2 Pi I 11/36]), 0}, {0, Exp[2 Pi I/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {1, 18},
        "symbol" -> "S_9^5"
      |>,
      <|
        "bar" -> 1,
        "base" -> 26,
        "class_id" -> "bS95",
        "class_label" -> "bar 2S_9^5",
        "euler_sign" -> -1,
        "index" -> 53,
        "inverse" -> 51,
        "matrix" -> {{(-1 Exp[2 Pi I 5/36] + Exp[2 Pi I 11/36]), 0}, {0, -1 Exp[2 Pi I/36]}},
        "order" -> 36,
        "parity" -> -1,
        "su2_turn" -> {19, 18},
        "symbol" -> "bar S_9^5"
      |>,
      <|
        "bar" -> 0,
        "base" -> 27,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 54,
        "inverse" -> 55,
        "matrix" -> {{0, 1}, {-1, 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 27,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 55,
        "inverse" -> 54,
        "matrix" -> {{0, -1}, {1, 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 28,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 56,
        "inverse" -> 57,
        "matrix" -> {{0, Exp[2 Pi I 5/9]}, {-1 Exp[2 Pi I 4/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 28,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 57,
        "inverse" -> 56,
        "matrix" -> {{0, -1 Exp[2 Pi I 5/9]}, {Exp[2 Pi I 4/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 29,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 58,
        "inverse" -> 59,
        "matrix" -> {{0, -1 Exp[2 Pi I/9]}, {(-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 29,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 59,
        "inverse" -> 58,
        "matrix" -> {{0, Exp[2 Pi I/9]}, {(Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 30,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 60,
        "inverse" -> 61,
        "matrix" -> {{0, (-1 + -1 Exp[2 Pi I/3])}, {-1 Exp[2 Pi I/3], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 30,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 61,
        "inverse" -> 60,
        "matrix" -> {{0, (1 + Exp[2 Pi I/3])}, {Exp[2 Pi I/3], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 31,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 62,
        "inverse" -> 63,
        "matrix" -> {{0, -1 Exp[2 Pi I 2/9]}, {(-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 31,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 63,
        "inverse" -> 62,
        "matrix" -> {{0, Exp[2 Pi I 2/9]}, {(Exp[2 Pi I/9] + Exp[2 Pi I 4/9]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 32,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 64,
        "inverse" -> 65,
        "matrix" -> {{0, (-1 Exp[2 Pi I/9] + -1 Exp[2 Pi I 4/9])}, {-1 Exp[2 Pi I 2/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 32,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 65,
        "inverse" -> 64,
        "matrix" -> {{0, (Exp[2 Pi I/9] + Exp[2 Pi I 4/9])}, {Exp[2 Pi I 2/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 33,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 66,
        "inverse" -> 67,
        "matrix" -> {{0, -1 Exp[2 Pi I/3]}, {(-1 + -1 Exp[2 Pi I/3]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 33,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 67,
        "inverse" -> 66,
        "matrix" -> {{0, Exp[2 Pi I/3]}, {(1 + Exp[2 Pi I/3]), 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 34,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 68,
        "inverse" -> 69,
        "matrix" -> {{0, (-1 Exp[2 Pi I 2/9] + -1 Exp[2 Pi I 5/9])}, {-1 Exp[2 Pi I/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 34,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 69,
        "inverse" -> 68,
        "matrix" -> {{0, (Exp[2 Pi I 2/9] + Exp[2 Pi I 5/9])}, {Exp[2 Pi I/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {3, 2},
        "symbol" -> "bar sigma_v"
      |>,
      <|
        "bar" -> 0,
        "base" -> 35,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> 1,
        "index" -> 70,
        "inverse" -> 71,
        "matrix" -> {{0, -1 Exp[2 Pi I 4/9]}, {Exp[2 Pi I 5/9], 0}},
        "order" -> 4,
        "parity" -> -1,
        "su2_turn" -> {1, 2},
        "symbol" -> "sigma_v"
      |>,
      <|
        "bar" -> 1,
        "base" -> 35,
        "class_id" -> "sv",
        "class_label" -> "18sigma_v",
        "euler_sign" -> -1,
        "index" -> 71,
        "inverse" -> 70,
        "matrix" -> {{0, Exp[2 Pi I 4/9]}, {-1 Exp[2 Pi I 5/9], 0}},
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
        27,
        26,
        28,
        29,
        30,
        31,
        32,
        33,
        39,
        38,
        42,
        43,
        36,
        37,
        46,
        47,
        40,
        41,
        50,
        51,
        44,
        45,
        52,
        53,
        48,
        49,
        70,
        71,
        55,
        54,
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
        26,
        27,
        29,
        28,
        31,
        30,
        33,
        32,
        38,
        39,
        43,
        42,
        37,
        36,
        47,
        46,
        41,
        40,
        51,
        50,
        45,
        44,
        53,
        52,
        49,
        48,
        71,
        70,
        54,
        55,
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
        30,
        31,
        32,
        33,
        34,
        35,
        18,
        19,
        40,
        41,
        37,
        36,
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
        50,
        51,
        57,
        56,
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
        31,
        30,
        33,
        32,
        35,
        34,
        19,
        18,
        41,
        40,
        36,
        37,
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
        51,
        50,
        56,
        57,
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
        25,
        24,
        27,
        26,
        28,
        29,
        30,
        31,
        43,
        42,
        46,
        47,
        39,
        38,
        50,
        51,
        36,
        37,
        52,
        53,
        40,
        41,
        48,
        49,
        44,
        45,
        68,
        69,
        71,
        70,
        55,
        54,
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
        24,
        25,
        26,
        27,
        29,
        28,
        31,
        30,
        42,
        43,
        47,
        46,
        38,
        39,
        51,
        50,
        37,
        36,
        53,
        52,
        41,
        40,
        49,
        48,
        45,
        44,
        69,
        68,
        70,
        71,
        54,
        55,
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
        29,
        28,
        31,
        30,
        32,
        33,
        34,
        35,
        18,
        19,
        20,
        21,
        44,
        45,
        41,
        40,
        48,
        49,
        37,
        36,
        52,
        53,
        38,
        39,
        50,
        51,
        42,
        43,
        46,
        47,
        59,
        58,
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
        57,
        56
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
        28,
        29,
        30,
        31,
        33,
        32,
        35,
        34,
        19,
        18,
        21,
        20,
        45,
        44,
        40,
        41,
        49,
        48,
        36,
        37,
        53,
        52,
        39,
        38,
        51,
        50,
        43,
        42,
        47,
        46,
        58,
        59,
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
        56,
        57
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
        23,
        22,
        25,
        24,
        27,
        26,
        28,
        29,
        47,
        46,
        50,
        51,
        43,
        42,
        52,
        53,
        39,
        38,
        48,
        49,
        36,
        37,
        44,
        45,
        40,
        41,
        66,
        67,
        69,
        68,
        71,
        70,
        55,
        54,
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
        22,
        23,
        24,
        25,
        26,
        27,
        29,
        28,
        46,
        47,
        51,
        50,
        42,
        43,
        53,
        52,
        38,
        39,
        49,
        48,
        37,
        36,
        45,
        44,
        41,
        40,
        67,
        66,
        68,
        69,
        70,
        71,
        54,
        55,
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
        18,
        19,
        20,
        21,
        22,
        23,
        48,
        49,
        45,
        44,
        52,
        53,
        41,
        40,
        50,
        51,
        37,
        36,
        46,
        47,
        38,
        39,
        42,
        43,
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
        70,
        71,
        54,
        55,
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
        19,
        18,
        21,
        20,
        23,
        22,
        49,
        48,
        44,
        45,
        53,
        52,
        40,
        41,
        51,
        50,
        36,
        37,
        47,
        46,
        39,
        38,
        43,
        42,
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
        71,
        70,
        55,
        54,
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
        21,
        20,
        23,
        22,
        25,
        24,
        27,
        26,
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
        40,
        41,
        36,
        37,
        64,
        65,
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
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
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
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
        41,
        40,
        37,
        36,
        65,
        64,
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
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
        29,
        28,
        31,
        30,
        33,
        32,
        35,
        34,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        52,
        53,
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
        37,
        36,
        38,
        39,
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
        54,
        55,
        57,
        56,
        59,
        58,
        61,
        60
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
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        19,
        18,
        21,
        20,
        23,
        22,
        25,
        24,
        53,
        52,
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
        36,
        37,
        39,
        38,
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
        55,
        54,
        56,
        57,
        58,
        59,
        60,
        61
      },
      {
        18,
        19,
        20,
        21,
        34,
        35,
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
        17,
        16,
        13,
        12,
        9,
        8,
        5,
        4,
        54,
        55,
        56,
        57,
        70,
        71,
        58,
        59,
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
        37,
        36,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40
      },
      {
        19,
        18,
        21,
        20,
        35,
        34,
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
        16,
        17,
        12,
        13,
        8,
        9,
        4,
        5,
        55,
        54,
        57,
        56,
        71,
        70,
        59,
        58,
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
        36,
        37,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41
      },
      {
        20,
        21,
        22,
        23,
        18,
        19,
        24,
        25,
        34,
        35,
        26,
        27,
        32,
        33,
        29,
        28,
        30,
        31,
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
        17,
        16,
        13,
        12,
        9,
        8,
        57,
        56,
        58,
        59,
        54,
        55,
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
        41,
        40,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44
      },
      {
        21,
        20,
        23,
        22,
        19,
        18,
        25,
        24,
        35,
        34,
        27,
        26,
        33,
        32,
        28,
        29,
        31,
        30,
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
        16,
        17,
        12,
        13,
        8,
        9,
        56,
        57,
        59,
        58,
        55,
        54,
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
        40,
        41,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45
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
        18,
        19,
        29,
        28,
        34,
        35,
        31,
        30,
        32,
        33,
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
        17,
        16,
        13,
        12,
        59,
        58,
        60,
        61,
        57,
        56,
        62,
        63,
        54,
        55,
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
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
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
        21,
        20,
        27,
        26,
        19,
        18,
        28,
        29,
        35,
        34,
        30,
        31,
        33,
        32,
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
        16,
        17,
        12,
        13,
        58,
        59,
        61,
        60,
        56,
        57,
        63,
        62,
        55,
        54,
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
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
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
        29,
        28,
        20,
        21,
        31,
        30,
        18,
        19,
        33,
        32,
        34,
        35,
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
        17,
        16,
        61,
        60,
        62,
        63,
        59,
        58,
        64,
        65,
        57,
        56,
        66,
        67,
        54,
        55,
        68,
        69,
        70,
        71,
        49,
        48,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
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
        28,
        29,
        21,
        20,
        30,
        31,
        19,
        18,
        32,
        33,
        35,
        34,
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
        16,
        17,
        60,
        61,
        63,
        62,
        58,
        59,
        65,
        64,
        56,
        57,
        67,
        66,
        55,
        54,
        69,
        68,
        71,
        70,
        48,
        49,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53
      },
      {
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
        20,
        21,
        35,
        34,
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
        63,
        62,
        64,
        65,
        61,
        60,
        66,
        67,
        59,
        58,
        68,
        69,
        57,
        56,
        70,
        71,
        54,
        55,
        53,
        52,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50
      },
      {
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
        21,
        20,
        34,
        35,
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
        62,
        63,
        65,
        64,
        60,
        61,
        67,
        66,
        58,
        59,
        69,
        68,
        56,
        57,
        71,
        70,
        55,
        54,
        52,
        53,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51
      },
      {
        28,
        29,
        30,
        31,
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
        18,
        19,
        21,
        20,
        15,
        14,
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
        64,
        65,
        67,
        66,
        62,
        63,
        69,
        68,
        60,
        61,
        71,
        70,
        58,
        59,
        55,
        54,
        56,
        57,
        50,
        51,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47
      },
      {
        29,
        28,
        31,
        30,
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
        19,
        18,
        20,
        21,
        14,
        15,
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
        65,
        64,
        66,
        67,
        63,
        62,
        68,
        69,
        61,
        60,
        70,
        71,
        59,
        58,
        54,
        55,
        57,
        56,
        51,
        50,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46
      },
      {
        30,
        31,
        32,
        33,
        28,
        29,
        34,
        35,
        27,
        26,
        18,
        19,
        25,
        24,
        20,
        21,
        23,
        22,
        11,
        10,
        15,
        14,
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
        66,
        67,
        69,
        68,
        64,
        65,
        71,
        70,
        62,
        63,
        55,
        54,
        60,
        61,
        56,
        57,
        58,
        59,
        46,
        47,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43
      },
      {
        31,
        30,
        33,
        32,
        29,
        28,
        35,
        34,
        26,
        27,
        19,
        18,
        24,
        25,
        21,
        20,
        22,
        23,
        10,
        11,
        14,
        15,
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
        67,
        66,
        68,
        69,
        65,
        64,
        70,
        71,
        63,
        62,
        54,
        55,
        61,
        60,
        57,
        56,
        59,
        58,
        47,
        46,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42
      },
      {
        32,
        33,
        34,
        35,
        30,
        31,
        18,
        19,
        28,
        29,
        20,
        21,
        27,
        26,
        22,
        23,
        25,
        24,
        7,
        6,
        11,
        10,
        15,
        14,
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
        68,
        69,
        71,
        70,
        66,
        67,
        55,
        54,
        64,
        65,
        56,
        57,
        62,
        63,
        58,
        59,
        60,
        61,
        42,
        43,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39
      },
      {
        33,
        32,
        35,
        34,
        31,
        30,
        19,
        18,
        29,
        28,
        21,
        20,
        26,
        27,
        23,
        22,
        24,
        25,
        6,
        7,
        10,
        11,
        14,
        15,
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
        69,
        68,
        70,
        71,
        67,
        66,
        54,
        55,
        65,
        64,
        57,
        56,
        63,
        62,
        59,
        58,
        61,
        60,
        43,
        42,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38
      },
      {
        34,
        35,
        18,
        19,
        32,
        33,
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
        27,
        26,
        3,
        2,
        7,
        6,
        11,
        10,
        15,
        14,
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
        70,
        71,
        55,
        54,
        68,
        69,
        56,
        57,
        66,
        67,
        58,
        59,
        64,
        65,
        60,
        61,
        62,
        63,
        38,
        39,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36
      },
      {
        35,
        34,
        19,
        18,
        33,
        32,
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
        26,
        27,
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15,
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
        71,
        70,
        54,
        55,
        69,
        68,
        57,
        56,
        67,
        66,
        59,
        58,
        65,
        64,
        61,
        60,
        63,
        62,
        39,
        38,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37
      },
      {
        36,
        37,
        39,
        38,
        40,
        41,
        43,
        42,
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
        58,
        59,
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
        34,
        35
      },
      {
        37,
        36,
        38,
        39,
        41,
        40,
        42,
        43,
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
        59,
        58,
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
        35,
        34
      },
      {
        38,
        39,
        42,
        43,
        37,
        36,
        46,
        47,
        41,
        40,
        50,
        51,
        45,
        44,
        52,
        53,
        49,
        48,
        70,
        71,
        54,
        55,
        57,
        56,
        59,
        58,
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
        16,
        17,
        12,
        13,
        35,
        34,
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
        29,
        28,
        31,
        30,
        33,
        32
      },
      {
        39,
        38,
        43,
        42,
        36,
        37,
        47,
        46,
        40,
        41,
        51,
        50,
        44,
        45,
        53,
        52,
        48,
        49,
        71,
        70,
        55,
        54,
        56,
        57,
        58,
        59,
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
        17,
        16,
        13,
        12,
        34,
        35,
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
        28,
        29,
        30,
        31,
        32,
        33
      },
      {
        40,
        41,
        36,
        37,
        44,
        45,
        39,
        38,
        48,
        49,
        43,
        42,
        52,
        53,
        47,
        46,
        50,
        51,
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
        67,
        66,
        69,
        68,
        71,
        70,
        55,
        54,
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
        14,
        15,
        20,
        21,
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
        34,
        35,
        18,
        19
      },
      {
        41,
        40,
        37,
        36,
        45,
        44,
        38,
        39,
        49,
        48,
        42,
        43,
        53,
        52,
        46,
        47,
        51,
        50,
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
        66,
        67,
        68,
        69,
        70,
        71,
        54,
        55,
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
        15,
        14,
        21,
        20,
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
        37,
        36,
        52,
        53,
        41,
        40,
        48,
        49,
        45,
        44,
        68,
        69,
        70,
        71,
        54,
        55,
        57,
        56,
        59,
        58,
        60,
        61,
        62,
        63,
        64,
        65,
        66,
        67,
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
        16,
        17,
        4,
        5,
        12,
        13,
        8,
        9,
        33,
        32,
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
        29,
        28,
        31,
        30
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
        36,
        37,
        53,
        52,
        40,
        41,
        49,
        48,
        44,
        45,
        69,
        68,
        71,
        70,
        55,
        54,
        56,
        57,
        58,
        59,
        61,
        60,
        63,
        62,
        65,
        64,
        67,
        66,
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
        17,
        16,
        5,
        4,
        13,
        12,
        9,
        8,
        32,
        33,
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
        28,
        29,
        30,
        31
      },
      {
        44,
        45,
        40,
        41,
        48,
        49,
        36,
        37,
        52,
        53,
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
        69,
        68,
        71,
        70,
        55,
        54,
        56,
        57,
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
        14,
        15,
        6,
        7,
        10,
        11,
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
        18,
        19,
        20,
        21
      },
      {
        45,
        44,
        41,
        40,
        49,
        48,
        37,
        36,
        53,
        52,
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
        68,
        69,
        70,
        71,
        54,
        55,
        57,
        56,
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
        15,
        14,
        7,
        6,
        11,
        10,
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
        19,
        18,
        21,
        20
      },
      {
        46,
        47,
        50,
        51,
        42,
        43,
        52,
        53,
        38,
        39,
        48,
        49,
        37,
        36,
        44,
        45,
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
        57,
        56,
        58,
        59,
        60,
        61,
        62,
        63,
        64,
        65,
        10,
        11,
        15,
        14,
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
        31,
        30,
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
        29,
        28
      },
      {
        47,
        46,
        51,
        50,
        43,
        42,
        53,
        52,
        39,
        38,
        49,
        48,
        36,
        37,
        45,
        44,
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
        56,
        57,
        59,
        58,
        61,
        60,
        63,
        62,
        65,
        64,
        11,
        10,
        14,
        15,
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
        30,
        31,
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
        28,
        29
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
        50,
        51,
        36,
        37,
        46,
        47,
        39,
        38,
        42,
        43,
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
        55,
        54,
        56,
        57,
        58,
        59,
        13,
        12,
        8,
        9,
        17,
        16,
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
        24,
        25,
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
        51,
        50,
        37,
        36,
        47,
        46,
        38,
        39,
        43,
        42,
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
        54,
        55,
        57,
        56,
        59,
        58,
        12,
        13,
        9,
        8,
        16,
        17,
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
        25,
        24,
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
        38,
        39,
        40,
        41,
        37,
        36,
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
        29,
        28,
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
        39,
        38,
        41,
        40,
        36,
        37,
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
        28,
        29,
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
        52,
        53,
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
        36,
        37,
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
        55,
        54,
        56,
        57,
        58,
        59,
        60,
        61,
        17,
        16,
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
        53,
        52,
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
        37,
        36,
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
        54,
        55,
        57,
        56,
        59,
        58,
        61,
        60,
        16,
        17,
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
        54,
        55,
        57,
        56,
        70,
        71,
        59,
        58,
        68,
        69,
        61,
        60,
        66,
        67,
        63,
        62,
        64,
        65,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        19,
        18,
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
        31,
        30,
        26,
        27,
        29,
        28,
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
        55,
        54,
        56,
        57,
        71,
        70,
        58,
        59,
        69,
        68,
        60,
        61,
        67,
        66,
        62,
        63,
        65,
        64,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        18,
        19,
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
        30,
        31,
        27,
        26,
        28,
        29,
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
        56,
        57,
        58,
        59,
        55,
        54,
        60,
        61,
        71,
        70,
        62,
        63,
        69,
        68,
        64,
        65,
        67,
        66,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        20,
        21,
        23,
        22,
        18,
        19,
        25,
        24,
        34,
        35,
        27,
        26,
        32,
        33,
        28,
        29,
        30,
        31,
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
        16,
        17,
        12,
        13,
        8,
        9
      },
      {
        57,
        56,
        59,
        58,
        54,
        55,
        61,
        60,
        70,
        71,
        63,
        62,
        68,
        69,
        65,
        64,
        66,
        67,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        21,
        20,
        22,
        23,
        19,
        18,
        24,
        25,
        35,
        34,
        26,
        27,
        33,
        32,
        29,
        28,
        31,
        30,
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
        17,
        16,
        13,
        12,
        9,
        8
      },
      {
        58,
        59,
        60,
        61,
        56,
        57,
        62,
        63,
        55,
        54,
        64,
        65,
        71,
        70,
        66,
        67,
        69,
        68,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        22,
        23,
        25,
        24,
        20,
        21,
        27,
        26,
        18,
        19,
        28,
        29,
        34,
        35,
        30,
        31,
        32,
        33,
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
        16,
        17,
        12,
        13
      },
      {
        59,
        58,
        61,
        60,
        57,
        56,
        63,
        62,
        54,
        55,
        65,
        64,
        70,
        71,
        67,
        66,
        68,
        69,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        23,
        22,
        24,
        25,
        21,
        20,
        26,
        27,
        19,
        18,
        29,
        28,
        35,
        34,
        31,
        30,
        33,
        32,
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
        17,
        16,
        13,
        12
      },
      {
        60,
        61,
        62,
        63,
        58,
        59,
        64,
        65,
        56,
        57,
        66,
        67,
        55,
        54,
        68,
        69,
        71,
        70,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        24,
        25,
        27,
        26,
        22,
        23,
        28,
        29,
        20,
        21,
        30,
        31,
        18,
        19,
        32,
        33,
        34,
        35,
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
        16,
        17
      },
      {
        61,
        60,
        63,
        62,
        59,
        58,
        65,
        64,
        57,
        56,
        67,
        66,
        54,
        55,
        69,
        68,
        70,
        71,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        25,
        24,
        26,
        27,
        23,
        22,
        29,
        28,
        21,
        20,
        31,
        30,
        19,
        18,
        33,
        32,
        35,
        34,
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
        17,
        16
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
        58,
        59,
        68,
        69,
        56,
        57,
        70,
        71,
        55,
        54,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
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
        20,
        21,
        34,
        35,
        18,
        19,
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
        14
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
        59,
        58,
        69,
        68,
        57,
        56,
        71,
        70,
        54,
        55,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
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
        21,
        20,
        35,
        34,
        19,
        18,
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
        15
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
        58,
        59,
        54,
        55,
        56,
        57,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        41,
        40,
        36,
        37,
        39,
        38,
        43,
        42,
        47,
        46,
        29,
        28,
        30,
        31,
        26,
        27,
        32,
        33,
        24,
        25,
        34,
        35,
        22,
        23,
        18,
        19,
        20,
        21,
        15,
        14,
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
        59,
        58,
        55,
        54,
        57,
        56,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        40,
        41,
        37,
        36,
        38,
        39,
        42,
        43,
        46,
        47,
        28,
        29,
        31,
        30,
        27,
        26,
        33,
        32,
        25,
        24,
        35,
        34,
        23,
        22,
        19,
        18,
        21,
        20,
        14,
        15,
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
        54,
        55,
        60,
        61,
        57,
        56,
        58,
        59,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        45,
        44,
        40,
        41,
        36,
        37,
        39,
        38,
        43,
        42,
        31,
        30,
        32,
        33,
        29,
        28,
        34,
        35,
        26,
        27,
        18,
        19,
        24,
        25,
        20,
        21,
        22,
        23,
        11,
        10,
        14,
        15,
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
        55,
        54,
        61,
        60,
        56,
        57,
        59,
        58,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        44,
        45,
        41,
        40,
        37,
        36,
        38,
        39,
        42,
        43,
        30,
        31,
        33,
        32,
        28,
        29,
        35,
        34,
        27,
        26,
        19,
        18,
        25,
        24,
        21,
        20,
        23,
        22,
        10,
        11,
        15,
        14,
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
        68,
        69,
        70,
        71,
        66,
        67,
        54,
        55,
        64,
        65,
        57,
        56,
        62,
        63,
        59,
        58,
        60,
        61,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        49,
        48,
        44,
        45,
        40,
        41,
        36,
        37,
        39,
        38,
        33,
        32,
        34,
        35,
        31,
        30,
        18,
        19,
        29,
        28,
        20,
        21,
        26,
        27,
        22,
        23,
        24,
        25,
        7,
        6,
        10,
        11,
        14,
        15,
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
        69,
        68,
        71,
        70,
        67,
        66,
        55,
        54,
        65,
        64,
        56,
        57,
        63,
        62,
        58,
        59,
        61,
        60,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        48,
        49,
        45,
        44,
        41,
        40,
        37,
        36,
        38,
        39,
        32,
        33,
        35,
        34,
        30,
        31,
        19,
        18,
        28,
        29,
        21,
        20,
        27,
        26,
        23,
        22,
        25,
        24,
        6,
        7,
        11,
        10,
        15,
        14,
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
        70,
        71,
        54,
        55,
        68,
        69,
        57,
        56,
        66,
        67,
        59,
        58,
        64,
        65,
        61,
        60,
        62,
        63,
        39,
        38,
        43,
        42,
        47,
        46,
        51,
        50,
        53,
        52,
        48,
        49,
        44,
        45,
        40,
        41,
        36,
        37,
        35,
        34,
        18,
        19,
        33,
        32,
        20,
        21,
        31,
        30,
        22,
        23,
        29,
        28,
        24,
        25,
        26,
        27,
        3,
        2,
        6,
        7,
        10,
        11,
        14,
        15,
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
        71,
        70,
        55,
        54,
        69,
        68,
        56,
        57,
        67,
        66,
        58,
        59,
        65,
        64,
        60,
        61,
        63,
        62,
        38,
        39,
        42,
        43,
        46,
        47,
        50,
        51,
        52,
        53,
        49,
        48,
        45,
        44,
        41,
        40,
        37,
        36,
        34,
        35,
        19,
        18,
        32,
        33,
        21,
        20,
        30,
        31,
        23,
        22,
        28,
        29,
        25,
        24,
        27,
        26,
        2,
        3,
        7,
        6,
        11,
        10,
        15,
        14,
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
      "A1pp",
      "A2pp",
      "E1pp",
      "E2pp",
      "E3pp",
      "E4pp",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h",
      "E17h"
    },
    "kind" -> "table",
    "n_irreps" -> 21,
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
        "a" -> "E1p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_5/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1p",
        "b" -> "E17h",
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
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3p",
        "b" -> "E17h",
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
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4p",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A1pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_17/2",
        "terms" -> {<|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_15/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_13/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_11/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_9/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_7/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_5/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "A2pp",
        "b" -> "E17h",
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
        "display" -> "E_15/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E15h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_13/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E13h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_7/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E7h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E2pp",
        "b" -> "E17h",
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
        "display" -> "E_7/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_11/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E11h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E1h",
        "diagonal" -> False,
        "display" -> "E_9/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E9h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E3h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E5h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_17/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E17h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1/2 + E_15/2",
        "terms" -> {<|"irrep" -> "E1h", "mult" -> 1|>, <|"irrep" -> "E15h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3/2 + E_13/2",
        "terms" -> {<|"irrep" -> "E3h", "mult" -> 1|>, <|"irrep" -> "E13h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_5/2 + E_11/2",
        "terms" -> {<|"irrep" -> "E5h", "mult" -> 1|>, <|"irrep" -> "E11h", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E4pp",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_7/2 + E_9/2",
        "terms" -> {<|"irrep" -> "E7h", "mult" -> 1|>, <|"irrep" -> "E9h", "mult" -> 1|>}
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
        "display" -> "E_4' + E_4''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_3' + E_4''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3' + E_2''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1' + E_2''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E1h",
        "b" -> "E17h",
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
        "display" -> "E_2' + E_4''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_3' + E_3''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_4' + E_2''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_1' + E_4''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E3h",
        "b" -> "E15h",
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
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_1' + E_2''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E5h",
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
        "a" -> "E5h",
        "b" -> "E7h",
        "diagonal" -> False,
        "display" -> "E_3' + E_1''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_2' + E_2''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_1' + E_3''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_4' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E4p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_1' + E_4''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E5h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3' + E_2''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E7h",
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
        "a" -> "E7h",
        "b" -> "E9h",
        "diagonal" -> False,
        "display" -> "E_1' + E_1''",
        "terms" -> {<|"irrep" -> "E1p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E11h",
        "diagonal" -> False,
        "display" -> "E_2' + A_1'' + A_2''",
        "terms" -> {
          <|"irrep" -> "E2p", "mult" -> 1|>,
          <|"irrep" -> "A1pp", "mult" -> 1|>,
          <|"irrep" -> "A2pp", "mult" -> 1|>
        }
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
        "display" -> "E_4' + E_2''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E7h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_3' + E_4''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E9h",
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
        "display" -> "E_2' + E_2''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E2pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_3' + E_3''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E9h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_4' + E_4''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E11h",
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
        "a" -> "E11h",
        "b" -> "E13h",
        "diagonal" -> False,
        "display" -> "E_3' + E_1''",
        "terms" -> {<|"irrep" -> "E3p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_2' + E_4''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E4pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E11h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_4' + E_3''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E13h",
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
        "a" -> "E13h",
        "b" -> "E15h",
        "diagonal" -> False,
        "display" -> "E_4' + E_1''",
        "terms" -> {<|"irrep" -> "E4p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E13h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_2' + E_3''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E3pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E15h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E15h",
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
        "a" -> "E15h",
        "b" -> "E17h",
        "diagonal" -> False,
        "display" -> "E_2' + E_1''",
        "terms" -> {<|"irrep" -> "E2p", "mult" -> 1|>, <|"irrep" -> "E1pp", "mult" -> 1|>}
      |>,
      <|
        "a" -> "E17h",
        "antisymmetric" -> {<|"irrep" -> "A1p", "mult" -> 1|>},
        "b" -> "E17h",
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
    "vector_products" -> "rotation/D9h#/fusion/products"
  |>,
  "group" -> <|
    "abstract_type" -> "Z_9 : Q_8",
    "alternative_names" -> {},
    "altmann_T" -> 38,
    "automorphisms" -> <|
      "class_orbits" -> {
        {"E"},
        {"bE"},
        {"C9", "bC92", "bC94"},
        {"bC9", "C92", "C94"},
        {"C3"},
        {"bC3"},
        {"C2", "sv"},
        {"sh"},
        {"S9", "bS9", "S97", "bS97", "S95", "bS95"},
        {"S3", "bS3"}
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
        {"C2"},
        {"sh"},
        {"S9"},
        {"bS9"},
        {"S97"},
        {"bS97"},
        {"S3"},
        {"bS3"},
        {"S95"},
        {"bS95"},
        {"sv"}
      },
      "induced_irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p"},
        {"E2p"},
        {"E3p"},
        {"E4p"},
        {"A1pp"},
        {"A2pp"},
        {"E1pp"},
        {"E2pp"},
        {"E3pp"},
        {"E4pp"},
        {"E1h"},
        {"E3h"},
        {"E5h"},
        {"E7h"},
        {"E9h"},
        {"E11h"},
        {"E13h"},
        {"E15h"},
        {"E17h"}
      },
      "induced_order" -> 36,
      "inner_order" -> 36,
      "irrep_orbits" -> {
        {"A1p"},
        {"A2p"},
        {"E1p", "E2p", "E4p"},
        {"E3p"},
        {"A1pp", "A2pp"},
        {"E1pp", "E2pp", "E4pp"},
        {"E3pp"},
        {"E1h", "E5h", "E7h", "E11h", "E13h", "E17h"},
        {"E3h", "E15h"},
        {"E9h"}
      },
      "order" -> 432,
      "outer_order" -> 12
    |>,
    "center" -> <|
      "double_class" -> "2C1",
      "index" -> 36,
      "node" -> "n01",
      "order" -> 2,
      "symbol" -> "2C_1"
    |>,
    "centralizer" -> <|"normalizer_index" -> 36, "symbol" -> "2C_i"|>,
    "commutator_subgroup" -> <|
      "double_class" -> "2C9",
      "index" -> 4,
      "node" -> "n12",
      "order" -> 18,
      "symbol" -> "2C_9"
    |>,
    "conway_smith" -> <|"reason" -> "not-in-source", "value" -> Null|>,
    "cover_of" -> "rotation/D9h#",
    "gap_smallgroup_id" -> {72, 4},
    "hermann_mauguin" -> "^d-18m2",
    "hk" -> <|"H" -> "2D_18", "K" -> "2D_9"|>,
    "normalizer" -> <|"index" -> 2, "symbol" -> "2D_18h"|>,
    "order" -> 72,
    "product_form" -> <|
      "count" -> <|"direct" -> 0, "semidirect" -> 1|>,
      "decomposable" -> True,
      "direct" -> {},
      "semidirect" -> {
        <|
          "H" -> <|
            "class_ids" -> {"C92", "C94", "E", "bC3", "bC9"},
            "class_size" -> 1,
            "double_class" -> "C9",
            "node" -> "n08",
            "order" -> 9,
            "symbol" -> "C_9"
          |>,
          "K" -> <|
            "class_ids" -> {"C2", "E", "bE", "sh", "sv"},
            "class_size" -> 9,
            "double_class" -> "2C2v",
            "node" -> "n07",
            "order" -> 8,
            "symbol" -> "2C_2v"
          |>,
          "symbol" -> "C_9 : 2C_2v"
        |>
      },
      "su2_subgroup" -> <|
        "double_class" -> "2D9",
        "improper_complements" -> {},
        "index" -> 2,
        "node" -> "n14",
        "symbol" -> "2D_9"
      |>
    |>,
    "schur_multiplier" -> <|"invariants" -> {}, "order" -> 1|>,
    "su2_subgroup" -> "2D_9",
    "symbol" -> "2D_9h",
    "symmetry_number" -> "rotation/D9h#/group/symmetry_number"
  |>,
  "harmonics" -> "rotation/D9h#/fundamental_domain/harmonics",
  "invariants" -> <|
    "binary" -> <|
      "generators" -> {
        <|"degree" -> 4, "poly" -> <|"2" -> 1|>|>,
        <|"degree" -> 36, "poly" -> <|"0" -> 1, "36" -> 1|>|>,
        <|"degree" -> 38, "poly" -> <|"1" -> 1, "37" -> -1|>|>
      },
      "hilbert_series" -> <|
        "denominator" -> {4, 36},
        "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
      |>,
      "image_order" -> 72,
      "relation" -> <|
        "degree" -> 76,
        "terms" -> {
          <|"exponents" -> {0, 0, 2}, "value" -> 1|>,
          <|"exponents" -> {1, 2, 0}, "value" -> -1|>,
          <|"exponents" -> {19, 0, 0}, "value" -> 4|>
        }
      |>,
      "semi_invariants" -> {
        <|
          "generators" -> {
            <|"degree" -> 2, "poly" -> <|"1" -> 1|>|>,
            <|"degree" -> 36, "poly" -> <|"0" -> 1, "36" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "A_2'",
          "irrep_id" -> "A2p"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 18, "poly" -> <|"0" -> 1, "18" -> -1|>|>,
            <|"degree" -> 20, "poly" -> <|"1" -> 1, "19" -> 1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "A_1''",
          "irrep_id" -> "A1pp"
        |>,
        <|
          "generators" -> {
            <|"degree" -> 18, "poly" -> <|"0" -> 1, "18" -> 1|>|>,
            <|"degree" -> 20, "poly" -> <|"1" -> 1, "19" -> -1|>|>
          },
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1}
          |>,
          "irrep" -> "A_2''",
          "irrep_id" -> "A2pp"
        |>
      },
      "type" -> "D_20"
    |>,
    "molien" -> <|
      "irreps" -> {
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|"denominator" -> {4, 4}, "numerator" -> {1, 0, 0, 0, 0, 0, 1}|>,
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 12},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "dim" -> 2,
          "hilbert_series" -> <|
            "denominator" -> {4, 36},
            "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
          |>,
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>
      },
      "levels" -> {}
    |>,
    "vector_pairs" -> "rotation/D9h#/invariants/vector_pairs"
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
      |>
    },
    "rule" -> "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  |>,
  "level_couplings" -> <|
    "file" -> "data/level_couplings/2D9h.json.gz",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E5h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E7h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E9h",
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
          "axial" -> <|"denominator" -> {1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {1, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E11h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E13h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E15h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 1}|>
        |>
      |>,
      <|
        "dimension" -> 2,
        "level" -> "E17h",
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "axial" -> <|"denominator" -> {2, 9}, "numerator" -> {0, 5, 0, 3, 0, 0, 1, 0, 5, 0, 2}|>,
          "polar" -> <|"denominator" -> {2, 9}, "numerator" -> {2, 0, 5, 0, 1, 0, 0, 3, 0, 5}|>
        |>
      |>
    }
  |>,
  "orbifold" -> "rotation/D9h#/orbifold",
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
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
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
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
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
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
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
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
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
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "A_1''", "irrep_id" -> "A1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "A_2''", "irrep_id" -> "A2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_3'",
        "orbital_id" -> "E3p",
        "terms" -> {
          <|"irrep" -> "E_5/2", "irrep_id" -> "E5h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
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
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
        "orbital" -> "A_1''",
        "orbital_id" -> "A1pp",
        "terms" -> {<|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>},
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
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
        },
        "twoS" -> 7
      |>,
      <|
        "orbital" -> "A_2''",
        "orbital_id" -> "A2pp",
        "terms" -> {<|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>},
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
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
        },
        "twoS" -> 5
      |>,
      <|
        "orbital" -> "E_2''",
        "orbital_id" -> "E2pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 2|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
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
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "multiplicity" -> 2|>,
          <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "multiplicity" -> 2|>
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
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_1''", "irrep_id" -> "E1pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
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
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>
        },
        "twoS" -> 1
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 2
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_7/2", "irrep_id" -> "E7h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_9/2", "irrep_id" -> "E9h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "multiplicity" -> 1|>,
          <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "multiplicity" -> 1|>
        },
        "twoS" -> 3
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 4
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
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
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
        "terms" -> {
          <|"irrep" -> "E_1'", "irrep_id" -> "E1p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2'", "irrep_id" -> "E2p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3'", "irrep_id" -> "E3p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4'", "irrep_id" -> "E4p", "multiplicity" -> 1|>,
          <|"irrep" -> "E_2''", "irrep_id" -> "E2pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_3''", "irrep_id" -> "E3pp", "multiplicity" -> 1|>,
          <|"irrep" -> "E_4''", "irrep_id" -> "E4pp", "multiplicity" -> 1|>
        },
        "twoS" -> 6
      |>,
      <|
        "orbital" -> "E_4''",
        "orbital_id" -> "E4pp",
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
                "irrep" -> "E_15/2",
                "irrep_id" -> "E15h",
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
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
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
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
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
                "irrep" -> "E_15/2",
                "irrep_id" -> "E15h",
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
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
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
                "irrep" -> "E_11/2",
                "irrep_id" -> "E11h",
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
                "irrep" -> "E_13/2",
                "irrep_id" -> "E13h",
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
                "irrep" -> "E_17/2",
                "irrep_id" -> "E17h",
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
                "irrep" -> "E_13/2",
                "irrep_id" -> "E13h",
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
                "irrep" -> "E_15/2",
                "irrep_id" -> "E15h",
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
        <|"irrep" -> "E_11/2", "irrep_id" -> "E11h", "residues" -> {2, 11, 16, 25}|>,
        <|"irrep" -> "E_13/2", "irrep_id" -> "E13h", "residues" -> {4, 13, 14, 23}|>,
        <|"irrep" -> "E_15/2", "irrep_id" -> "E15h", "residues" -> {6, 12, 15, 21}|>,
        <|"irrep" -> "E_17/2", "irrep_id" -> "E17h", "residues" -> {8, 10, 17, 19}|>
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
          "formula" -> "floor(2J/36) + floor((2J+1)/36) + 1",
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "formula" -> "floor((2J+3)/36) + floor((2J+33)/36)",
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "formula" -> "floor((2J+5)/36) + floor((2J+31)/36)",
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "formula" -> "floor((2J+7)/36) + floor((2J+29)/36)",
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|"formula" -> "floor((2J+9)/18)", "irrep" -> "E_9/2", "irrep_id" -> "E9h"|>,
        <|
          "formula" -> "floor((2J+11)/36) + floor((2J+25)/36)",
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "formula" -> "floor((2J+13)/36) + floor((2J+23)/36)",
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "formula" -> "floor((2J+15)/36) + floor((2J+21)/36)",
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "formula" -> "floor((2J+17)/36) + floor((2J+19)/36)",
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>
      },
      "parity_label_map" -> <|
        "E_1/2" -> "E_17/2",
        "E_11/2" -> "E_7/2",
        "E_13/2" -> "E_5/2",
        "E_15/2" -> "E_3/2",
        "E_17/2" -> "E_1/2",
        "E_3/2" -> "E_15/2",
        "E_5/2" -> "E_13/2",
        "E_7/2" -> "E_11/2",
        "E_9/2" -> "E_9/2"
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
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 19,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> 19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> -19|>}, "mu" -> 2|>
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
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 21,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> 21|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> -1, "twoM" -> -21|>}, "mu" -> 2|>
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
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h",
          "kappa" -> 2,
          "kind" -> "partner_pair",
          "seed_twoM" -> 19,
          "twoJ" -> 21,
          "vectors" -> {
            <|"components" -> {<|"e" -> 1, "twoM" -> 19|>}, "mu" -> 1|>,
            <|"components" -> {<|"e" -> 1, "twoM" -> -19|>}, "mu" -> 2|>
          }
        |>
      },
      "twoJ_max" -> 21,
      "twoJ_min" -> 1,
      "vector_count" -> 132
    |>,
    "generating_function" -> <|
      "denominator" -> {2, 36},
      "numerators" -> {
        <|
          "coefficients" -> {0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_1/2",
          "irrep_id" -> "E1h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_3/2",
          "irrep_id" -> "E3h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_5/2",
          "irrep_id" -> "E5h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_7/2",
          "irrep_id" -> "E7h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_9/2",
          "irrep_id" -> "E9h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_11/2",
          "irrep_id" -> "E11h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_13/2",
          "irrep_id" -> "E13h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
          "irrep" -> "E_15/2",
          "irrep_id" -> "E15h"
        |>,
        <|
          "coefficients" -> {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1},
          "irrep" -> "E_17/2",
          "irrep_id" -> "E17h"
        |>
      }
    |>,
    "integer_J" -> "rotation/D9h#/subduction_basis",
    "status" -> "closed-form"
  |>,
  "subduction_embeddings" -> <|
    "alternative_table_count" -> 1,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1", "index" -> 36, "order" -> 2, "symbol" -> "2C_1"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/0/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 11, 13},
        "id" -> "n02",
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
        "preimage_node" -> "n06",
        "subgroup" -> <|"double_class" -> "C3", "index" -> 24, "order" -> 3, "symbol" -> "C_3"|>,
        "transversal" -> {0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23, 36, 37, 38, 39, 40, 41, 54, 55, 56, 57, 58, 59}
      |>,
      <|
        "class_size" -> 9,
        "elements" -> {0, 1, 18, 19},
        "id" -> "n03",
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2", "index" -> 18, "order" -> 4, "symbol" -> "2C_2"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 36, 38, 40, 42, 44, 46, 48, 50, 52},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/1/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 36, 37},
        "id" -> "n04",
        "monomorphism" -> <|
          "count" -> 2,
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
              "g_class" -> "sh",
              "g_index" -> 36,
              "g_symbol" -> "sigma_h",
              "h_index" -> 2,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 18, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/2/subduction"
      |>,
      <|
        "class_size" -> 9,
        "elements" -> {0, 1, 54, 55},
        "id" -> "n05",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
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
              "g_class" -> "sv",
              "g_index" -> 54,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C1v", "index" -> 18, "order" -> 4, "symbol" -> "2C_1v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/3/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11, 12, 13},
        "id" -> "n06",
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
            "irrep" -> "E3h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C3", "index" -> 12, "order" -> 6, "symbol" -> "2C_3"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22, 36, 38, 40, 54, 56, 58},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/4/subduction"
      |>,
      <|
        "alternative_settings" -> {
          <|
            "map" -> {0, 1, 18, 19, 54, 55, 37, 36},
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
                "g_class" -> "sv",
                "g_index" -> 54,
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
              |>
            },
            "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/5/alternative_settings/0/subduction"
          |>
        },
        "class_size" -> 9,
        "elements" -> {0, 1, 18, 19, 36, 37, 54, 55},
        "id" -> "n07",
        "monomorphism" -> <|
          "count" -> 8,
          "determined" -> False,
          "distinct_subductions" -> 2,
          "map" -> {0, 1, 18, 19, 36, 37, 54, 55},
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
              "g_class" -> "sh",
              "g_index" -> 36,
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C2v", "index" -> 9, "order" -> 8, "symbol" -> "2C_2v"|>,
        "transversal" -> {0, 2, 4, 6, 8, 10, 12, 14, 16},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/5/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16},
        "id" -> "n08",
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
        "preimage_node" -> "n12",
        "subgroup" -> <|"double_class" -> "C9", "index" -> 8, "order" -> 9, "symbol" -> "C_9"|>,
        "transversal" -> {0, 1, 18, 19, 36, 37, 54, 55}
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31},
        "id" -> "n09",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13, 18, 19, 25, 24, 31, 30},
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
            "irrep" -> "E1h",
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
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> -1, "i" -> 2|>}|>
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
            "irrep" -> "E9h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D3", "index" -> 6, "order" -> 12, "symbol" -> "2D_3"|>,
        "transversal" -> {0, 2, 4, 36, 38, 40},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/6/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49},
        "id" -> "n10",
        "monomorphism" -> <|
          "count" -> 2,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49},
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
              "g_class" -> "sh",
              "g_index" -> 36,
              "g_symbol" -> "sigma_h",
              "h_index" -> 6,
              "h_symbol" -> "sigma_h"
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
                "irrep" -> "E5hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E5hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E7h",
            "terms" -> {
              <|"irrep" -> "E5hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E5hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E3hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E3hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {
              <|"irrep" -> "E3hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E3hpp", "multiplicity" -> 1|>
            }
          |>,
          <|
            "blocks" -> {
              <|
                "N" -> 1,
                "irrep" -> "E1hp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "E1hpp",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E11h",
            "terms" -> {
              <|"irrep" -> "E1hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E1hpp", "multiplicity" -> 1|>
            }
          |>,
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "E5hp", "multiplicity" -> 1|>,
              <|"irrep" -> "E5hpp", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C3h", "index" -> 6, "order" -> 12, "symbol" -> "2C_3h"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/7/subduction"
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
        "id" -> "n11",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 67, 66},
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
              "g_class" -> "sv",
              "g_index" -> 54,
              "g_symbol" -> "sigma_v",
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
                "N" -> 2,
                "irrep" -> "1E3h",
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
                "irrep" -> "2E3h",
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
                  <|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>,
                  <|"mu" -> 2, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>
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
                "irrep" -> "1E3h",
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
                "irrep" -> "2E3h",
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
                "N" -> 2,
                "irrep" -> "1E3h",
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
                "irrep" -> "2E3h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C3v", "index" -> 6, "order" -> 12, "symbol" -> "2C_3v"|>,
        "transversal" -> {0, 2, 4, 18, 20, 22},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/8/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17},
        "id" -> "n12",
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
                "irrep" -> "A9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>}|>},
                "separation" -> "projection"
              |>,
              <|
                "N" -> 1,
                "irrep" -> "A9h",
                "kappa" -> 2,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "projection"
              |>
            },
            "dim" -> 2,
            "irrep" -> "E9h",
            "terms" -> {<|"irrep" -> "A9h", "multiplicity" -> 2|>}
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {
              <|"irrep" -> "1E1h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E1h", "multiplicity" -> 1|>
            }
          |>
        },
        "subgroup" -> <|"double_class" -> "2C9", "index" -> 4, "order" -> 18, "symbol" -> "2C_9"|>,
        "transversal" -> {0, 18, 36, 54},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/9/subduction"
      |>,
      <|
        "class_size" -> 3,
        "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
        "id" -> "n13",
        "monomorphism" -> <|
          "count" -> 12,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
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
              "g_class" -> "sh",
              "g_index" -> 36,
              "g_symbol" -> "sigma_h",
              "h_index" -> 12,
              "h_symbol" -> "sigma_h"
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
            "irrep" -> "E7h",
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
            "irrep" -> "E9h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E5h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D3h", "index" -> 3, "order" -> 24, "symbol" -> "2D_3h"|>,
        "transversal" -> {0, 2, 4},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/10/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35},
        "id" -> "n14",
        "monomorphism" -> <|
          "count" -> 36,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 20, 22, 23, 25, 24, 26, 27, 28, 29, 31, 30, 32, 33, 35, 34},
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
                "N" -> 2,
                "irrep" -> "1E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> 1, "i" -> 2|>}|>},
                "separation" -> "unique"
              |>,
              <|
                "N" -> 2,
                "irrep" -> "2E9h",
                "kappa" -> 1,
                "partners" -> {<|"mu" -> 1, "terms" -> {<|"e" -> 1, "i" -> 1|>, <|"e" -> -1, "i" -> 2|>}|>},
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2D9", "index" -> 2, "order" -> 36, "symbol" -> "2D_9"|>,
        "transversal" -> {0, 36},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/11/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
        "id" -> "n15",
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
              "g_class" -> "sh",
              "g_index" -> 36,
              "g_symbol" -> "sigma_h",
              "h_index" -> 18,
              "h_symbol" -> "sigma_h"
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2C9h", "index" -> 2, "order" -> 36, "symbol" -> "2C_9h"|>,
        "transversal" -> {0, 18},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/12/subduction"
      |>,
      <|
        "class_size" -> 1,
        "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71},
        "id" -> "n16",
        "monomorphism" -> <|
          "count" -> 36,
          "determined" -> True,
          "distinct_subductions" -> 1,
          "map" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 59, 58, 60, 61, 63, 62, 64, 65, 67, 66, 68, 69, 71, 70},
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
              "g_class" -> "sv",
              "g_index" -> 54,
              "g_symbol" -> "sigma_v",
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
                "N" -> 2,
                "irrep" -> "1E9h",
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
                "irrep" -> "2E9h",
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
              <|"irrep" -> "1E9h", "multiplicity" -> 1|>,
              <|"irrep" -> "2E9h", "multiplicity" -> 1|>
            }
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
            "irrep" -> "E11h",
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
            "irrep" -> "E13h",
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
            "irrep" -> "E15h",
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
            "irrep" -> "E17h",
            "terms" -> {<|"irrep" -> "E1h", "multiplicity" -> 1|>}
          |>
        },
        "subgroup" -> <|"double_class" -> "2C9v", "index" -> 2, "order" -> 36, "symbol" -> "2C_9v"|>,
        "transversal" -> {0, 18},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/13/subduction"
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
          71
        },
        "id" -> "n17",
        "monomorphism" -> <|
          "count" -> 36,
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
              "g_class" -> "sh",
              "g_index" -> 36,
              "g_symbol" -> "sigma_h",
              "h_index" -> 36,
              "h_symbol" -> "sigma_h"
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
          |>
        },
        "subgroup" -> <|"double_class" -> "2D9h", "index" -> 1, "order" -> 72, "symbol" -> "2D_9h"|>,
        "transversal" -> {0},
        "vector_subduction" -> "rotation/D9h#/subduction_embeddings/embeddings/14/subduction"
      |>
    },
    "embeddings_with_alternative_settings" -> 1
  |>,
  "subduction_parent" -> <|
    "domain" -> "half-integer J",
    "embedding" -> <|"id" -> "2D_9h/standard"|>,
    "integer_J" -> "rotation/D9h#/subduction_o3",
    "parities" -> <|
      "g" -> <|
        "increment" -> <|
          "E11h" -> 2,
          "E13h" -> 2,
          "E15h" -> 2,
          "E17h" -> 2,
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
            "E1h" -> 3,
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
            "E1h" -> 3,
            "E3h" -> 3,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 2,
            "E17h" -> 2,
            "E1h" -> 3,
            "E3h" -> 3,
            "E5h" -> 3,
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
            "E17h" -> 1,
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
            "E17h" -> 1,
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
            "E17h" -> 3,
            "E1h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 2,
            "E15h" -> 3,
            "E17h" -> 3,
            "E1h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>,
          <|
            "E11h" -> 2,
            "E13h" -> 3,
            "E15h" -> 3,
            "E17h" -> 3,
            "E1h" -> 2,
            "E3h" -> 2,
            "E5h" -> 2,
            "E7h" -> 2,
            "E9h" -> 2
          |>
        }
      |>
    |>,
    "period" -> 18,
    "twoJ_max_tabulated" -> 41
  |>,
  "subgroup_lattice" -> <|
    "counts" -> <|
      "double_classes" -> 17,
      "double_classes_by_order" -> <|
        "1" -> 1,
        "12" -> 3,
        "18" -> 1,
        "2" -> 1,
        "24" -> 1,
        "3" -> 1,
        "36" -> 3,
        "4" -> 2,
        "6" -> 1,
        "72" -> 1,
        "8" -> 1,
        "9" -> 1
      |>,
      "g_classes" -> 18,
      "g_classes_by_order" -> <|
        "1" -> 1,
        "12" -> 3,
        "18" -> 1,
        "2" -> 1,
        "24" -> 1,
        "3" -> 1,
        "36" -> 3,
        "4" -> 3,
        "6" -> 1,
        "72" -> 1,
        "8" -> 1,
        "9" -> 1
      |>,
      "subgroups" -> 48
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
        "index" -> 3,
        "lower" -> "n00",
        "upper" -> "n02",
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
        "upper" -> "n03",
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
        "upper" -> "n04",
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
        "upper" -> "n05",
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
        "upper" -> "n06",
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
        "index" -> 3,
        "lower" -> "n02",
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
          "upper_elements" -> {0, 3, 5, 6, 8, 11, 13, 14, 16}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n03",
        "upper" -> "n07",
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
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 54, 55}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n03",
        "upper" -> "n09",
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
        "lower" -> "n04",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 36, 37},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 54, 55}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n04",
        "upper" -> "n10",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 36, 37},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n05",
        "upper" -> "n07",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 54, 55},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"},
          "upper_elements" -> {0, 1, 18, 19, 36, 37, 54, 55}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n05",
        "upper" -> "n11",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 54, 55},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
          },
          "lower_symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"},
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n06",
        "upper" -> "n09",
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
        "lower" -> "n06",
        "upper" -> "n10",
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
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49}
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
        "lower" -> "n06",
        "upper" -> "n12",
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
        "index" -> 3,
        "lower" -> "n07",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 18, 19, 36, 37, 54, 55},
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
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67}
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
        "lower" -> "n09",
        "upper" -> "n13",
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
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n09",
        "upper" -> "n14",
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
        "lower" -> "n10",
        "upper" -> "n13",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
            "sigma_h",
            "bar sigma_h",
            "S_3",
            "bar S_3",
            "S_3^5",
            "bar S_3^5"
          },
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n10",
        "upper" -> "n15",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
            "sigma_h",
            "bar sigma_h",
            "S_3",
            "bar S_3",
            "S_3^5",
            "bar S_3^5"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53}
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
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
          "lower_poles" -> {
            <|"kind" -> "none"|>,
            <|"kind" -> "none"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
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
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v"
          },
          "upper_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 3,
        "lower" -> "n11",
        "upper" -> "n16",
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
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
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
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v",
            "sigma_v",
            "bar sigma_v"
          },
          "upper_elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71}
        |>
      |>,
      <|
        "embeddings_in_upper" -> 1,
        "index" -> 2,
        "lower" -> "n12",
        "upper" -> "n14",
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
        "lower" -> "n12",
        "upper" -> "n15",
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
        "lower" -> "n12",
        "upper" -> "n16",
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
        "index" -> 3,
        "lower" -> "n13",
        "upper" -> "n17",
        "witness" -> <|
          "conjugator" -> 0,
          "conjugator_symbol" -> "E",
          "lower_elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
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
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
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
            "sigma_h",
            "bar sigma_h",
            "S_3",
            "bar S_3",
            "S_3^5",
            "bar S_3^5",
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
            71
          }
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
        "lower" -> "n15",
        "upper" -> "n17",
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
            "sigma_h",
            "bar sigma_h",
            "S_9",
            "bar S_9",
            "S_9^17",
            "bar S_9^17",
            "S_9^11",
            "bar S_9^11",
            "S_9^7",
            "bar S_9^7",
            "S_3",
            "bar S_3",
            "S_3^5",
            "bar S_3^5",
            "S_9^13",
            "bar S_9^13",
            "S_9^5",
            "bar S_9^5"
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
        "lower" -> "n16",
        "upper" -> "n17",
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
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                0
              },
              "kind" -> "plane_normal"
            |>,
            <|
              "cartesian" -> {
                (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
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
          "node" -> "n17"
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 2
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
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
        "id" -> "n02",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 3
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 18, 19}, "node" -> "n03"|>,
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
            "class_ids" -> {"C2", "E", "bE"},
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
        "id" -> "n03",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 54, 55}, "node" -> "n07"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C1v",
        "double_symbol" -> "2C_s",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|"conjugator" -> 0, "conjugator_symbol" -> "E", "elements" -> {0, 1, 36, 37}|>
          },
          "representative" -> <|
            "class_ids" -> {"E", "bE", "sh"},
            "elements" -> {0, 1, 36, 37},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "sigma_h", "bar sigma_h"}
          |>
        |>,
        "id" -> "n04",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1, 54, 55}, "node" -> "n05"|>,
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
            "class_ids" -> {"E", "bE", "sv"},
            "elements" -> {0, 1, 54, 55},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>
            },
            "symbols" -> {"E", "bar E", "sigma_v", "bar sigma_v"}
          |>
        |>,
        "id" -> "n05",
        "index" -> 18,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 54, 55}, "node" -> "n07"|>,
        "normalizer_order" -> 8,
        "order" -> 4
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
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
        "id" -> "n06",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 6
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 9,
        "double_class" -> "2C2v",
        "double_symbol" -> "2C_2v",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 18, 19, 36, 37, 54, 55}
            |>,
            <|
              "conjugator" -> 16,
              "conjugator_symbol" -> "C_9^5",
              "elements" -> {0, 1, 20, 21, 36, 37, 56, 57}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 22, 23, 36, 37, 58, 59}
            |>,
            <|
              "conjugator" -> 12,
              "conjugator_symbol" -> "C_3^2",
              "elements" -> {0, 1, 24, 25, 36, 37, 60, 61}
            |>,
            <|
              "conjugator" -> 6,
              "conjugator_symbol" -> "C_9^2",
              "elements" -> {0, 1, 26, 27, 36, 37, 62, 63}
            |>,
            <|
              "conjugator" -> 8,
              "conjugator_symbol" -> "C_9^7",
              "elements" -> {0, 1, 28, 29, 36, 37, 64, 65}
            |>,
            <|
              "conjugator" -> 10,
              "conjugator_symbol" -> "C_3",
              "elements" -> {0, 1, 30, 31, 36, 37, 66, 67}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 32, 33, 36, 37, 68, 69}
            |>,
            <|
              "conjugator" -> 14,
              "conjugator_symbol" -> "C_9^4",
              "elements" -> {0, 1, 34, 35, 36, 37, 70, 71}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "E", "bE", "sh", "sv"},
            "elements" -> {0, 1, 18, 19, 36, 37, 54, 55},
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
        "id" -> "n07",
        "index" -> 9,
        "normal" -> False,
        "normalizer" -> <|"elements" -> {0, 1, 18, 19, 36, 37, 54, 55}, "node" -> "n07"|>,
        "normalizer_order" -> 8,
        "order" -> 8
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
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
        "id" -> "n08",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 9
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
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
            "class_ids" -> {"C2", "C3", "E", "bC3", "bE"},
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
        "id" -> "n09",
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
          "node" -> "n13"
        |>,
        "normalizer_order" -> 24,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C3h",
        "double_symbol" -> "2C_3h",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C3", "E", "S3", "bC3", "bE", "bS3", "sh"},
            "elements" -> {0, 1, 10, 11, 12, 13, 36, 37, 46, 47, 48, 49},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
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
              "sigma_h",
              "bar sigma_h",
              "S_3",
              "bar S_3",
              "S_3^5",
              "bar S_3^5"
            }
          |>
        |>,
        "id" -> "n10",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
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
            "class_ids" -> {"C3", "E", "bC3", "bE", "sv"},
            "elements" -> {0, 1, 10, 11, 12, 13, 54, 55, 60, 61, 66, 67},
            "poles" -> {
              <|"kind" -> "none"|>,
              <|"kind" -> "none"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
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
        "index" -> 6,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
          "node" -> "n13"
        |>,
        "normalizer_order" -> 24,
        "order" -> 12
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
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
        "id" -> "n12",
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
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 18
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 3,
        "double_class" -> "2D3h",
        "double_symbol" -> "2D_3h",
        "embedding" -> <|
          "kind" -> "G-conjugacy class of subgroups",
          "members" -> {
            <|
              "conjugator" -> 0,
              "conjugator_symbol" -> "E",
              "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67}
            |>,
            <|
              "conjugator" -> 4,
              "conjugator_symbol" -> "C_9^8",
              "elements" -> {0, 1, 10, 11, 12, 13, 20, 21, 26, 27, 32, 33, 36, 37, 46, 47, 48, 49, 56, 57, 62, 63, 68, 69}
            |>,
            <|
              "conjugator" -> 2,
              "conjugator_symbol" -> "C_9",
              "elements" -> {0, 1, 10, 11, 12, 13, 22, 23, 28, 29, 34, 35, 36, 37, 46, 47, 48, 49, 58, 59, 64, 65, 70, 71}
            |>
          },
          "representative" -> <|
            "class_ids" -> {"C2", "C3", "E", "S3", "bC3", "bE", "bS3", "sh", "sv"},
            "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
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
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 0, 1}, "kind" -> "axis"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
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
              "sigma_h",
              "bar sigma_h",
              "S_3",
              "bar S_3",
              "S_3^5",
              "bar S_3^5",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v",
              "sigma_v",
              "bar sigma_v"
            }
          |>
        |>,
        "id" -> "n13",
        "index" -> 3,
        "normal" -> False,
        "normalizer" -> <|
          "elements" -> {0, 1, 10, 11, 12, 13, 18, 19, 24, 25, 30, 31, 36, 37, 46, 47, 48, 49, 54, 55, 60, 61, 66, 67},
          "node" -> "n13"
        |>,
        "normalizer_order" -> 24,
        "order" -> 24
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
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
            "class_ids" -> {"C2", "C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE"},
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
            71
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|
          "elements" -> {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53},
          "node" -> "n15"
        |>,
        "class_size" -> 1,
        "double_class" -> "2C9h",
        "double_symbol" -> "2C_9h",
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
              "S3",
              "S9",
              "S95",
              "S97",
              "bC3",
              "bC9",
              "bC92",
              "bC94",
              "bE",
              "bS3",
              "bS9",
              "bS95",
              "bS97",
              "sh"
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
              "sigma_h",
              "bar sigma_h",
              "S_9",
              "bar S_9",
              "S_9^17",
              "bar S_9^17",
              "S_9^11",
              "bar S_9^11",
              "S_9^7",
              "bar S_9^7",
              "S_3",
              "bar S_3",
              "S_3^5",
              "bar S_3^5",
              "S_9^13",
              "bar S_9^13",
              "S_9^5",
              "bar S_9^5"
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
            71
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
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
            "class_ids" -> {"C3", "C9", "C92", "C94", "E", "bC3", "bC9", "bC92", "bC94", "bE", "sv"},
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
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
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
            71
          },
          "node" -> "n17"
        |>,
        "normalizer_order" -> 72,
        "order" -> 36
      |>,
      <|
        "centralizer" -> <|"elements" -> {0, 1}, "node" -> "n01"|>,
        "class_size" -> 1,
        "double_class" -> "2D9h",
        "double_symbol" -> "2D_9h",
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
              "S3",
              "S9",
              "S95",
              "S97",
              "bC3",
              "bC9",
              "bC92",
              "bC94",
              "bE",
              "bS3",
              "bS9",
              "bS95",
              "bS97",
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
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|"cartesian" -> {0, 1, 0}, "kind" -> "plane_normal"|>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I 4/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (-1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + 1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I/9] + 1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 4/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {(Exp[2 Pi I/12] + -1/2 Exp[2 Pi I 3/12]), (1/2), 0},
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I/36] + 1/2 Exp[2 Pi I 5/36] + -1/2 Exp[2 Pi I 7/36]),
                  (1/2 Exp[2 Pi I/9] + -1/2 Exp[2 Pi I 2/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
                  0
                },
                "kind" -> "plane_normal"
              |>,
              <|
                "cartesian" -> {
                  (1/2 Exp[2 Pi I 7/36] + -1/2 Exp[2 Pi I 11/36]),
                  (-1/2 Exp[2 Pi I 4/9] + -1/2 Exp[2 Pi I 5/9]),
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
              "sigma_h",
              "bar sigma_h",
              "S_9",
              "bar S_9",
              "S_9^17",
              "bar S_9^17",
              "S_9^11",
              "bar S_9^11",
              "S_9^7",
              "bar S_9^7",
              "S_3",
              "bar S_3",
              "S_3^5",
              "bar S_3^5",
              "S_9^13",
              "bar S_9^13",
              "S_9^5",
              "bar S_9^5",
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
            71
          },
          "node" -> "n17"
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
      "level" -> "E1h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 1, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 1}|>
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
      "level" -> "E5h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 1}|>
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
      "level" -> "E7h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 1}|>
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
      "level" -> "E9h",
      "series" -> <|
        "axial" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>,
        "polar" -> <|"denominator" -> {1, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 1}|>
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
      "level" -> "E11h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 1, 1}|>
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
      "level" -> "E13h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 0, 1, 1, 0, 0, 1}|>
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
      "level" -> "E15h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 2, 18},
          "numerator" -> {1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 0, 0, 1, 0, 0, 1, 0, 1}|>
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
      "level" -> "E17h",
      "series" -> <|
        "axial" -> <|
          "denominator" -> {1, 1, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "denominator" -> {1, 1, 18},
          "numerator" -> {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {1, 0, 1, 0, 0, 0, 0, 0, 0, 2}|>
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
          "denominator" -> {1, 1, 18},
          "numerator" -> {2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2}
        |>,
        "polar" -> <|"denominator" -> {2, 2, 9}, "numerator" -> {2, 0, 5, 0, 1, 0, 0, 3, 0, 5}|>
      |>
    |>
  }
|>;
