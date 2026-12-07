# 2C7h (2C_7h): data/json/2C7h.json as a GAP record.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
o3d := rec(
  ("character_table") := rec(
    ("class_count") := 28,
    ("classes") := [
      rec(
        ("ambivalent") := true,
        ("bar") := false,
        ("base_class") := "E",
        ("centralizer_order") := 28,
        ("display") := "E",
        ("element_order") := 1,
        ("id") := "E",
        ("inverse_class") := "E",
        ("label") := "E",
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 0, 1 ]
      ),
      rec(
        ("ambivalent") := true,
        ("bar") := true,
        ("base_class") := "E",
        ("centralizer_order") := 28,
        ("display") := "\\bar{E}",
        ("element_order") := 2,
        ("id") := "bE",
        ("inverse_class") := "bE",
        ("label") := "bar E",
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 1, 1 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C7",
        ("centralizer_order") := 28,
        ("display") := "C_{7}",
        ("element_order") := 14,
        ("id") := "C7",
        ("inverse_class") := "C76",
        ("label") := "C_7",
        ("power_map") := "C72",
        ("power_maps") := rec( ("2") := "C72", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 1, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C7",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}",
        ("element_order") := 7,
        ("id") := "bC7",
        ("inverse_class") := "bC76",
        ("label") := "bar C_7",
        ("power_map") := "C72",
        ("power_maps") := rec( ("2") := "C72", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 8, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C72",
        ("centralizer_order") := 28,
        ("display") := "C_{7}^{2}",
        ("element_order") := 7,
        ("id") := "C72",
        ("inverse_class") := "C75",
        ("label") := "C_7^2",
        ("power_map") := "bC74",
        ("power_maps") := rec( ("2") := "bC74", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 2, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C72",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}^{2}",
        ("element_order") := 14,
        ("id") := "bC72",
        ("inverse_class") := "bC75",
        ("label") := "bar C_7^2",
        ("power_map") := "bC74",
        ("power_maps") := rec( ("2") := "bC74", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 9, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C73",
        ("centralizer_order") := 28,
        ("display") := "C_{7}^{3}",
        ("element_order") := 14,
        ("id") := "C73",
        ("inverse_class") := "C74",
        ("label") := "C_7^3",
        ("power_map") := "bC76",
        ("power_maps") := rec( ("2") := "bC76", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 3, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C73",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}^{3}",
        ("element_order") := 7,
        ("id") := "bC73",
        ("inverse_class") := "bC74",
        ("label") := "bar C_7^3",
        ("power_map") := "bC76",
        ("power_maps") := rec( ("2") := "bC76", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 10, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C74",
        ("centralizer_order") := 28,
        ("display") := "C_{7}^{4}",
        ("element_order") := 14,
        ("id") := "C74",
        ("inverse_class") := "C73",
        ("label") := "C_7^4",
        ("power_map") := "bC7",
        ("power_maps") := rec( ("2") := "bC7", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 11, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C74",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}^{4}",
        ("element_order") := 7,
        ("id") := "bC74",
        ("inverse_class") := "bC73",
        ("label") := "bar C_7^4",
        ("power_map") := "bC7",
        ("power_maps") := rec( ("2") := "bC7", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 4, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C75",
        ("centralizer_order") := 28,
        ("display") := "C_{7}^{5}",
        ("element_order") := 7,
        ("id") := "C75",
        ("inverse_class") := "C72",
        ("label") := "C_7^5",
        ("power_map") := "bC73",
        ("power_maps") := rec( ("2") := "bC73", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 12, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C75",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}^{5}",
        ("element_order") := 14,
        ("id") := "bC75",
        ("inverse_class") := "bC72",
        ("label") := "bar C_7^5",
        ("power_map") := "bC73",
        ("power_maps") := rec( ("2") := "bC73", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 5, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "C76",
        ("centralizer_order") := 28,
        ("display") := "C_{7}^{6}",
        ("element_order") := 14,
        ("id") := "C76",
        ("inverse_class") := "C7",
        ("label") := "C_7^6",
        ("power_map") := "C75",
        ("power_maps") := rec( ("2") := "C75", ("7") := "bE" ),
        ("size") := 1,
        ("su2_turn") := [ 13, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "C76",
        ("centralizer_order") := 28,
        ("display") := "\\bar{C}_{7}^{6}",
        ("element_order") := 7,
        ("id") := "bC76",
        ("inverse_class") := "bC7",
        ("label") := "bar C_7^6",
        ("power_map") := "C75",
        ("power_maps") := rec( ("2") := "C75", ("7") := "E" ),
        ("size") := 1,
        ("su2_turn") := [ 6, 7 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "sh",
        ("centralizer_order") := 28,
        ("display") := "\\sigma_{h}",
        ("element_order") := 4,
        ("id") := "sh",
        ("inverse_class") := "bsh",
        ("label") := "sigma_h",
        ("power_map") := "bE",
        ("power_maps") := rec( ("2") := "bE", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 1, 2 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "sh",
        ("centralizer_order") := 28,
        ("display") := "\\bar{\\sigma}_{h}",
        ("element_order") := 4,
        ("id") := "bsh",
        ("inverse_class") := "sh",
        ("label") := "bar sigma_h",
        ("power_map") := "bE",
        ("power_maps") := rec( ("2") := "bE", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 3, 2 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S7",
        ("centralizer_order") := 28,
        ("display") := "S_{7}",
        ("element_order") := 28,
        ("id") := "S7",
        ("inverse_class") := "S713",
        ("label") := "S_7",
        ("power_map") := "bC72",
        ("power_maps") := rec( ("2") := "bC72", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 23, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S7",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}",
        ("element_order") := 28,
        ("id") := "bS7",
        ("inverse_class") := "bS713",
        ("label") := "bar S_7",
        ("power_map") := "bC72",
        ("power_maps") := rec( ("2") := "bC72", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 9, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S79",
        ("centralizer_order") := 28,
        ("display") := "S_{7}^{9}",
        ("element_order") := 28,
        ("id") := "S79",
        ("inverse_class") := "S75",
        ("label") := "S_7^9",
        ("power_map") := "C74",
        ("power_maps") := rec( ("2") := "C74", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 25, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S79",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}^{9}",
        ("element_order") := 28,
        ("id") := "bS79",
        ("inverse_class") := "bS75",
        ("label") := "bar S_7^9",
        ("power_map") := "C74",
        ("power_maps") := rec( ("2") := "C74", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 11, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S73",
        ("centralizer_order") := 28,
        ("display") := "S_{7}^{3}",
        ("element_order") := 28,
        ("id") := "S73",
        ("inverse_class") := "S711",
        ("label") := "S_7^3",
        ("power_map") := "C76",
        ("power_maps") := rec( ("2") := "C76", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 27, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S73",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}^{3}",
        ("element_order") := 28,
        ("id") := "bS73",
        ("inverse_class") := "bS711",
        ("label") := "bar S_7^3",
        ("power_map") := "C76",
        ("power_maps") := rec( ("2") := "C76", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 13, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S711",
        ("centralizer_order") := 28,
        ("display") := "S_{7}^{11}",
        ("element_order") := 28,
        ("id") := "S711",
        ("inverse_class") := "S73",
        ("label") := "S_7^11",
        ("power_map") := "C7",
        ("power_maps") := rec( ("2") := "C7", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 1, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S711",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}^{11}",
        ("element_order") := 28,
        ("id") := "bS711",
        ("inverse_class") := "bS73",
        ("label") := "bar S_7^11",
        ("power_map") := "C7",
        ("power_maps") := rec( ("2") := "C7", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 15, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S75",
        ("centralizer_order") := 28,
        ("display") := "S_{7}^{5}",
        ("element_order") := 28,
        ("id") := "S75",
        ("inverse_class") := "S79",
        ("label") := "S_7^5",
        ("power_map") := "C73",
        ("power_maps") := rec( ("2") := "C73", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 3, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S75",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}^{5}",
        ("element_order") := 28,
        ("id") := "bS75",
        ("inverse_class") := "bS79",
        ("label") := "bar S_7^5",
        ("power_map") := "C73",
        ("power_maps") := rec( ("2") := "C73", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 17, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := false,
        ("base_class") := "S713",
        ("centralizer_order") := 28,
        ("display") := "S_{7}^{13}",
        ("element_order") := 28,
        ("id") := "S713",
        ("inverse_class") := "S7",
        ("label") := "S_7^13",
        ("power_map") := "bC75",
        ("power_maps") := rec( ("2") := "bC75", ("7") := "sh" ),
        ("size") := 1,
        ("su2_turn") := [ 5, 14 ]
      ),
      rec(
        ("ambivalent") := false,
        ("bar") := true,
        ("base_class") := "S713",
        ("centralizer_order") := 28,
        ("display") := "\\bar{S}_{7}^{13}",
        ("element_order") := 28,
        ("id") := "bS713",
        ("inverse_class") := "bS7",
        ("label") := "bar S_7^13",
        ("power_map") := "bC75",
        ("power_maps") := rec( ("2") := "bC75", ("7") := "bsh" ),
        ("size") := 1,
        ("su2_turn") := [ 19, 14 ]
      )
    ],
    ("irreps") := [
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^4,
          E(7)^4,
          E(7),
          -1*E(7),
          -1*E(7)^5,
          E(7)^5,
          -1*E(7)^2,
          E(7)^2,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1*E(7)^3,
          E(7)^3,
          E(4),
          -1*E(4),
          -1*E(28)^9,
          E(28)^9,
          -1*E(28)^11,
          E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28),
          -1*E(28),
          E(28)^3,
          -1*E(28)^3,
          E(28)^5,
          -1*E(28)^5
        ],
        ("conjugate_of") := "E1hpp",
        ("dim") := 1,
        ("display") := "E_{1/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E1hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_1/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ E(7) ] ],
            [ [ -1*E(7) ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_1/2'",
        ("pair_label") := "E_1/2' E_1/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^2,
          E(7)^2,
          E(7)^4,
          -1*E(7)^4,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          -1*E(7),
          E(7),
          E(7)^3,
          -1*E(7)^3,
          -1*E(7)^5,
          E(7)^5,
          E(4),
          -1*E(4),
          -1*E(28),
          E(28),
          E(28)^9,
          -1*E(28)^9,
          E(28)^3,
          -1*E(28)^3,
          -1*E(28)^11,
          E(28)^11,
          -1*E(28)^5,
          E(28)^5,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11
        ],
        ("conjugate_of") := "E3hpp",
        ("dim") := 1,
        ("display") := "E_{3/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E3hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_3/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_3/2'",
        ("pair_label") := "E_3/2' E_3/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          E(7)^5,
          -1*E(7)^5,
          -1*E(7)^4,
          E(7)^4,
          -1*E(7)^3,
          E(7)^3,
          E(7)^2,
          -1*E(7)^2,
          -1*E(7),
          E(7),
          E(4),
          -1*E(4),
          E(28)^3,
          -1*E(28)^3,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)^9,
          E(28)^9,
          E(28)^5,
          -1*E(28)^5,
          -1*E(28),
          E(28),
          -1*E(28)^11,
          E(28)^11
        ],
        ("conjugate_of") := "E5hpp",
        ("dim") := 1,
        ("display") := "E_{5/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E5hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_5/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_5/2'",
        ("pair_label") := "E_5/2' E_5/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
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
          E(4),
          -1*E(4),
          E(4),
          -1*E(4),
          -1*E(4),
          E(4),
          E(4),
          -1*E(4),
          -1*E(4),
          E(4),
          E(4),
          -1*E(4),
          -1*E(4),
          E(4)
        ],
        ("conjugate_of") := "E7hpp",
        ("dim") := 1,
        ("display") := "E_{7/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E7hp",
        ("image") := "C_4",
        ("kernel") := "n03",
        ("label") := "E_7/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_7/2'",
        ("pair_label") := "E_7/2' E_7/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7),
          E(7),
          E(7)^2,
          -1*E(7)^2,
          -1*E(7)^3,
          E(7)^3,
          -1*E(7)^4,
          E(7)^4,
          E(7)^5,
          -1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          E(4),
          -1*E(4),
          E(28)^11,
          -1*E(28)^11,
          E(28),
          -1*E(28),
          -1*E(28)^5,
          E(28)^5,
          E(28)^9,
          -1*E(28)^9,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          -1*E(28)^3,
          E(28)^3
        ],
        ("conjugate_of") := "E9hpp",
        ("dim") := 1,
        ("display") := "E_{9/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E9hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_9/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_9/2'",
        ("pair_label") := "E_9/2' E_9/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^5,
          E(7)^5,
          E(7)^3,
          -1*E(7)^3,
          -1*E(7),
          E(7),
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          E(7)^4,
          -1*E(7)^4,
          -1*E(7)^2,
          E(7)^2,
          E(4),
          -1*E(4),
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)^5,
          -1*E(28)^5,
          E(28)^11,
          -1*E(28)^11,
          -1*E(28)^3,
          E(28)^3,
          -1*E(28)^9,
          E(28)^9,
          E(28),
          -1*E(28)
        ],
        ("conjugate_of") := "E11hpp",
        ("dim") := 1,
        ("display") := "E_{11/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E11hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_11/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_11/2'",
        ("pair_label") := "E_11/2' E_11/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^3,
          E(7)^3,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1*E(7)^2,
          E(7)^2,
          -1*E(7)^5,
          E(7)^5,
          E(7),
          -1*E(7),
          -1*E(7)^4,
          E(7)^4,
          E(4),
          -1*E(4),
          -1*E(28)^5,
          E(28)^5,
          -1*E(28)^3,
          E(28)^3,
          -1*E(28),
          E(28),
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          E(28)^11,
          -1*E(28)^11,
          E(28)^9,
          -1*E(28)^9
        ],
        ("conjugate_of") := "E13hpp",
        ("dim") := 1,
        ("display") := "E_{13/2}'",
        ("frobenius_schur") := 0,
        ("id") := "E13hp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_13/2'",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ E(7) ] ],
            [ [ -1*E(7) ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_13/2'",
        ("pair_label") := "E_13/2' E_13/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^3,
          E(7)^3,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1*E(7)^2,
          E(7)^2,
          -1*E(7)^5,
          E(7)^5,
          E(7),
          -1*E(7),
          -1*E(7)^4,
          E(7)^4,
          -1*E(4),
          E(4),
          E(28)^5,
          -1*E(28)^5,
          E(28)^3,
          -1*E(28)^3,
          E(28),
          -1*E(28),
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          -1*E(28)^11,
          E(28)^11,
          -1*E(28)^9,
          E(28)^9
        ],
        ("conjugate_of") := "E1hp",
        ("dim") := 1,
        ("display") := "E_{1/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E1hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_1/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ E(7) ] ],
            [ [ -1*E(7) ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_1/2''",
        ("pair_label") := "E_1/2' E_1/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^5,
          E(7)^5,
          E(7)^3,
          -1*E(7)^3,
          -1*E(7),
          E(7),
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          E(7)^4,
          -1*E(7)^4,
          -1*E(7)^2,
          E(7)^2,
          -1*E(4),
          E(4),
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)^5,
          E(28)^5,
          -1*E(28)^11,
          E(28)^11,
          E(28)^3,
          -1*E(28)^3,
          E(28)^9,
          -1*E(28)^9,
          -1*E(28),
          E(28)
        ],
        ("conjugate_of") := "E3hp",
        ("dim") := 1,
        ("display") := "E_{3/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E3hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_3/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_3/2''",
        ("pair_label") := "E_3/2' E_3/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7),
          E(7),
          E(7)^2,
          -1*E(7)^2,
          -1*E(7)^3,
          E(7)^3,
          -1*E(7)^4,
          E(7)^4,
          E(7)^5,
          -1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          -1*E(4),
          E(4),
          -1*E(28)^11,
          E(28)^11,
          -1*E(28),
          E(28),
          E(28)^5,
          -1*E(28)^5,
          -1*E(28)^9,
          E(28)^9,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          E(28)^3,
          -1*E(28)^3
        ],
        ("conjugate_of") := "E5hp",
        ("dim") := 1,
        ("display") := "E_{5/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E5hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_5/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^3 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_5/2''",
        ("pair_label") := "E_5/2' E_5/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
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
          -1*E(4),
          E(4),
          -1*E(4),
          E(4),
          E(4),
          -1*E(4),
          -1*E(4),
          E(4),
          E(4),
          -1*E(4),
          -1*E(4),
          E(4),
          E(4),
          -1*E(4)
        ],
        ("conjugate_of") := "E7hp",
        ("dim") := 1,
        ("display") := "E_{7/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E7hpp",
        ("image") := "C_4",
        ("kernel") := "n03",
        ("label") := "E_7/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1 ] ],
            [ [ 1 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(4) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_7/2''",
        ("pair_label") := "E_7/2' E_7/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          E(7)^5,
          -1*E(7)^5,
          -1*E(7)^4,
          E(7)^4,
          -1*E(7)^3,
          E(7)^3,
          E(7)^2,
          -1*E(7)^2,
          -1*E(7),
          E(7),
          -1*E(4),
          E(4),
          -1*E(28)^3,
          E(28)^3,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)^9,
          -1*E(28)^9,
          -1*E(28)^5,
          E(28)^5,
          E(28),
          -1*E(28),
          E(28)^11,
          -1*E(28)^11
        ],
        ("conjugate_of") := "E9hp",
        ("dim") := 1,
        ("display") := "E_{9/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E9hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_9/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_9/2''",
        ("pair_label") := "E_9/2' E_9/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^2,
          E(7)^2,
          E(7)^4,
          -1*E(7)^4,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          -1*E(7),
          E(7),
          E(7)^3,
          -1*E(7)^3,
          -1*E(7)^5,
          E(7)^5,
          -1*E(4),
          E(4),
          E(28),
          -1*E(28),
          -1*E(28)^9,
          E(28)^9,
          -1*E(28)^3,
          E(28)^3,
          E(28)^11,
          -1*E(28)^11,
          E(28)^5,
          -1*E(28)^5,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11
        ],
        ("conjugate_of") := "E11hp",
        ("dim") := 1,
        ("display") := "E_{11/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E11hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_11/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ E(7)^4 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ -1*E(7) ] ],
            [ [ E(7) ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28) ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ E(28)^5 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_11/2''",
        ("pair_label") := "E_11/2' E_11/2''",
        ("spinor") := true
      ),
      rec(
        ("bethe") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("bilbao") := rec( ("reason") := "not-in-source", ("value") := fail ),
        ("chi") := [
          1,
          -1,
          -1*E(7)^4,
          E(7)^4,
          E(7),
          -1*E(7),
          -1*E(7)^5,
          E(7)^5,
          -1*E(7)^2,
          E(7)^2,
          -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5,
          1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5,
          -1*E(7)^3,
          E(7)^3,
          -1*E(4),
          E(4),
          E(28)^9,
          -1*E(28)^9,
          E(28)^11,
          -1*E(28)^11,
          -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11,
          E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11,
          -1*E(28),
          E(28),
          -1*E(28)^3,
          E(28)^3,
          -1*E(28)^5,
          E(28)^5
        ],
        ("conjugate_of") := "E13hp",
        ("dim") := 1,
        ("display") := "E_{13/2}''",
        ("frobenius_schur") := 0,
        ("id") := "E13hpp",
        ("image") := "C_28",
        ("kernel") := "n00",
        ("label") := "E_13/2''",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1 ] ],
            [ [ -1*E(7)^4 ] ],
            [ [ E(7)^4 ] ],
            [ [ E(7) ] ],
            [ [ -1*E(7) ] ],
            [ [ -1*E(7)^5 ] ],
            [ [ E(7)^5 ] ],
            [ [ -1*E(7)^2 ] ],
            [ [ E(7)^2 ] ],
            [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
            [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
            [ [ -1*E(7)^3 ] ],
            [ [ E(7)^3 ] ],
            [ [ -1*E(4) ] ],
            [ [ E(4) ] ],
            [ [ E(28)^9 ] ],
            [ [ -1*E(28)^9 ] ],
            [ [ E(28)^11 ] ],
            [ [ -1*E(28)^11 ] ],
            [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
            [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
            [ [ -1*E(28) ] ],
            [ [ E(28) ] ],
            [ [ -1*E(28)^3 ] ],
            [ [ E(28)^3 ] ],
            [ [ -1*E(28)^5 ] ],
            [ [ E(28)^5 ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "E_13/2''",
        ("pair_label") := "E_13/2' E_13/2''",
        ("spinor") := true
      )
    ],
    ("vector_irreps") := "rotation/C7h#/character_table/irreps"
  ),
  ("clebsch_gordan") := rec(
    ("irreps") := [
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "1E3p",
      "2E3p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "1E3pp",
      "2E3pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E11hp",
      "E13hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp",
      "E11hpp",
      "E13hpp"
    ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E11hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E13hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E11hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E13hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "App",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hpp",
        ("b") := "E11hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E3pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13hpp",
        ("b") := "E13hpp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ],
    ("vector_products") := "rotation/C7h#/clebsch_gordan/products"
  ),
  ("elements") := rec(
    ("count") := 28,
    ("ebar_index") := 1,
    ("identity_index") := 0,
    ("items") := [
      rec(
        ("bar") := 0,
        ("base") := 0,
        ("class_id") := "E",
        ("class_label") := "E",
        ("euler_sign") := 1,
        ("index") := 0,
        ("inverse") := 0,
        ("matrix") := [ [ 1, 0 ], [ 0, 1 ] ],
        ("order") := 1,
        ("parity") := 1,
        ("su2_turn") := [ 0, 1 ],
        ("symbol") := "E"
      ),
      rec(
        ("bar") := 1,
        ("base") := 0,
        ("class_id") := "bE",
        ("class_label") := "bar E",
        ("euler_sign") := -1,
        ("index") := 1,
        ("inverse") := 1,
        ("matrix") := [ [ -1, 0 ], [ 0, -1 ] ],
        ("order") := 2,
        ("parity") := 1,
        ("su2_turn") := [ 1, 1 ],
        ("symbol") := "bar E"
      ),
      rec(
        ("bar") := 0,
        ("base") := 1,
        ("class_id") := "C7",
        ("class_label") := "C_7",
        ("euler_sign") := 1,
        ("index") := 2,
        ("inverse") := 12,
        ("matrix") := [ [ -1*E(7)^3, 0 ], [ 0, -1*E(7)^4 ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 1, 7 ],
        ("symbol") := "C_7"
      ),
      rec(
        ("bar") := 1,
        ("base") := 1,
        ("class_id") := "bC7",
        ("class_label") := "bar C_7",
        ("euler_sign") := -1,
        ("index") := 3,
        ("inverse") := 13,
        ("matrix") := [ [ E(7)^3, 0 ], [ 0, E(7)^4 ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 8, 7 ],
        ("symbol") := "bar C_7"
      ),
      rec(
        ("bar") := 0,
        ("base") := 2,
        ("class_id") := "C72",
        ("class_label") := "C_7^2",
        ("euler_sign") := 1,
        ("index") := 4,
        ("inverse") := 10,
        ("matrix") := [ [ -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5, 0 ], [ 0, E(7) ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 2, 7 ],
        ("symbol") := "C_7^2"
      ),
      rec(
        ("bar") := 1,
        ("base") := 2,
        ("class_id") := "bC72",
        ("class_label") := "bar C_7^2",
        ("euler_sign") := -1,
        ("index") := 5,
        ("inverse") := 11,
        ("matrix") := [ [ 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5, 0 ], [ 0, -1*E(7) ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 9, 7 ],
        ("symbol") := "bar C_7^2"
      ),
      rec(
        ("bar") := 0,
        ("base") := 3,
        ("class_id") := "C73",
        ("class_label") := "C_7^3",
        ("euler_sign") := 1,
        ("index") := 6,
        ("inverse") := 8,
        ("matrix") := [ [ -1*E(7)^2, 0 ], [ 0, -1*E(7)^5 ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 3, 7 ],
        ("symbol") := "C_7^3"
      ),
      rec(
        ("bar") := 1,
        ("base") := 3,
        ("class_id") := "bC73",
        ("class_label") := "bar C_7^3",
        ("euler_sign") := -1,
        ("index") := 7,
        ("inverse") := 9,
        ("matrix") := [ [ E(7)^2, 0 ], [ 0, E(7)^5 ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 10, 7 ],
        ("symbol") := "bar C_7^3"
      ),
      rec(
        ("bar") := 0,
        ("base") := 4,
        ("class_id") := "C74",
        ("class_label") := "C_7^4",
        ("euler_sign") := 1,
        ("index") := 8,
        ("inverse") := 6,
        ("matrix") := [ [ -1*E(7)^5, 0 ], [ 0, -1*E(7)^2 ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 11, 7 ],
        ("symbol") := "C_7^4"
      ),
      rec(
        ("bar") := 1,
        ("base") := 4,
        ("class_id") := "bC74",
        ("class_label") := "bar C_7^4",
        ("euler_sign") := -1,
        ("index") := 9,
        ("inverse") := 7,
        ("matrix") := [ [ E(7)^5, 0 ], [ 0, E(7)^2 ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 4, 7 ],
        ("symbol") := "bar C_7^4"
      ),
      rec(
        ("bar") := 0,
        ("base") := 5,
        ("class_id") := "C75",
        ("class_label") := "C_7^5",
        ("euler_sign") := 1,
        ("index") := 10,
        ("inverse") := 4,
        ("matrix") := [ [ E(7), 0 ], [ 0, -1+-1*E(7)+-1*E(7)^2+-1*E(7)^3+-1*E(7)^4+-1*E(7)^5 ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 12, 7 ],
        ("symbol") := "C_7^5"
      ),
      rec(
        ("bar") := 1,
        ("base") := 5,
        ("class_id") := "bC75",
        ("class_label") := "bar C_7^5",
        ("euler_sign") := -1,
        ("index") := 11,
        ("inverse") := 5,
        ("matrix") := [ [ -1*E(7), 0 ], [ 0, 1+E(7)+E(7)^2+E(7)^3+E(7)^4+E(7)^5 ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 5, 7 ],
        ("symbol") := "bar C_7^5"
      ),
      rec(
        ("bar") := 0,
        ("base") := 6,
        ("class_id") := "C76",
        ("class_label") := "C_7^6",
        ("euler_sign") := 1,
        ("index") := 12,
        ("inverse") := 2,
        ("matrix") := [ [ -1*E(7)^4, 0 ], [ 0, -1*E(7)^3 ] ],
        ("order") := 14,
        ("parity") := 1,
        ("su2_turn") := [ 13, 7 ],
        ("symbol") := "C_7^6"
      ),
      rec(
        ("bar") := 1,
        ("base") := 6,
        ("class_id") := "bC76",
        ("class_label") := "bar C_7^6",
        ("euler_sign") := -1,
        ("index") := 13,
        ("inverse") := 3,
        ("matrix") := [ [ E(7)^4, 0 ], [ 0, E(7)^3 ] ],
        ("order") := 7,
        ("parity") := 1,
        ("su2_turn") := [ 6, 7 ],
        ("symbol") := "bar C_7^6"
      ),
      rec(
        ("bar") := 0,
        ("base") := 7,
        ("class_id") := "sh",
        ("class_label") := "sigma_h",
        ("euler_sign") := 1,
        ("index") := 14,
        ("inverse") := 15,
        ("matrix") := [ [ -1*E(4), 0 ], [ 0, E(4) ] ],
        ("order") := 4,
        ("parity") := -1,
        ("su2_turn") := [ 1, 2 ],
        ("symbol") := "sigma_h"
      ),
      rec(
        ("bar") := 1,
        ("base") := 7,
        ("class_id") := "bsh",
        ("class_label") := "bar sigma_h",
        ("euler_sign") := -1,
        ("index") := 15,
        ("inverse") := 14,
        ("matrix") := [ [ E(4), 0 ], [ 0, -1*E(4) ] ],
        ("order") := 4,
        ("parity") := -1,
        ("su2_turn") := [ 3, 2 ],
        ("symbol") := "bar sigma_h"
      ),
      rec(
        ("bar") := 0,
        ("base") := 8,
        ("class_id") := "S7",
        ("class_label") := "S_7",
        ("euler_sign") := 1,
        ("index") := 16,
        ("inverse") := 26,
        ("matrix") := [ [ E(28)^5, 0 ], [ 0, -1*E(28)^9 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 23, 14 ],
        ("symbol") := "S_7"
      ),
      rec(
        ("bar") := 1,
        ("base") := 8,
        ("class_id") := "bS7",
        ("class_label") := "bar S_7",
        ("euler_sign") := -1,
        ("index") := 17,
        ("inverse") := 27,
        ("matrix") := [ [ -1*E(28)^5, 0 ], [ 0, E(28)^9 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 9, 14 ],
        ("symbol") := "bar S_7"
      ),
      rec(
        ("bar") := 0,
        ("base") := 9,
        ("class_id") := "S79",
        ("class_label") := "S_7^9",
        ("euler_sign") := 1,
        ("index") := 18,
        ("inverse") := 24,
        ("matrix") := [ [ E(28)^3, 0 ], [ 0, -1*E(28)^11 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 25, 14 ],
        ("symbol") := "S_7^9"
      ),
      rec(
        ("bar") := 1,
        ("base") := 9,
        ("class_id") := "bS79",
        ("class_label") := "bar S_7^9",
        ("euler_sign") := -1,
        ("index") := 19,
        ("inverse") := 25,
        ("matrix") := [ [ -1*E(28)^3, 0 ], [ 0, E(28)^11 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 11, 14 ],
        ("symbol") := "bar S_7^9"
      ),
      rec(
        ("bar") := 0,
        ("base") := 10,
        ("class_id") := "S73",
        ("class_label") := "S_7^3",
        ("euler_sign") := 1,
        ("index") := 20,
        ("inverse") := 22,
        ("matrix") := [ [ E(28), 0 ], [ 0, E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 27, 14 ],
        ("symbol") := "S_7^3"
      ),
      rec(
        ("bar") := 1,
        ("base") := 10,
        ("class_id") := "bS73",
        ("class_label") := "bar S_7^3",
        ("euler_sign") := -1,
        ("index") := 21,
        ("inverse") := 23,
        ("matrix") := [ [ -1*E(28), 0 ], [ 0, -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 13, 14 ],
        ("symbol") := "bar S_7^3"
      ),
      rec(
        ("bar") := 0,
        ("base") := 11,
        ("class_id") := "S711",
        ("class_label") := "S_7^11",
        ("euler_sign") := 1,
        ("index") := 22,
        ("inverse") := 20,
        ("matrix") := [ [ E(28)+-1*E(28)^3+E(28)^5+-1*E(28)^7+E(28)^9+-1*E(28)^11, 0 ], [ 0, E(28) ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 1, 14 ],
        ("symbol") := "S_7^11"
      ),
      rec(
        ("bar") := 1,
        ("base") := 11,
        ("class_id") := "bS711",
        ("class_label") := "bar S_7^11",
        ("euler_sign") := -1,
        ("index") := 23,
        ("inverse") := 21,
        ("matrix") := [ [ -1*E(28)+E(28)^3+-1*E(28)^5+E(28)^7+-1*E(28)^9+E(28)^11, 0 ], [ 0, -1*E(28) ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 15, 14 ],
        ("symbol") := "bar S_7^11"
      ),
      rec(
        ("bar") := 0,
        ("base") := 12,
        ("class_id") := "S75",
        ("class_label") := "S_7^5",
        ("euler_sign") := 1,
        ("index") := 24,
        ("inverse") := 18,
        ("matrix") := [ [ -1*E(28)^11, 0 ], [ 0, E(28)^3 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 3, 14 ],
        ("symbol") := "S_7^5"
      ),
      rec(
        ("bar") := 1,
        ("base") := 12,
        ("class_id") := "bS75",
        ("class_label") := "bar S_7^5",
        ("euler_sign") := -1,
        ("index") := 25,
        ("inverse") := 19,
        ("matrix") := [ [ E(28)^11, 0 ], [ 0, -1*E(28)^3 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 17, 14 ],
        ("symbol") := "bar S_7^5"
      ),
      rec(
        ("bar") := 0,
        ("base") := 13,
        ("class_id") := "S713",
        ("class_label") := "S_7^13",
        ("euler_sign") := 1,
        ("index") := 26,
        ("inverse") := 16,
        ("matrix") := [ [ -1*E(28)^9, 0 ], [ 0, E(28)^5 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 5, 14 ],
        ("symbol") := "S_7^13"
      ),
      rec(
        ("bar") := 1,
        ("base") := 13,
        ("class_id") := "bS713",
        ("class_label") := "bar S_7^13",
        ("euler_sign") := -1,
        ("index") := 27,
        ("inverse") := 17,
        ("matrix") := [ [ E(28)^9, 0 ], [ 0, -1*E(28)^5 ] ],
        ("order") := 28,
        ("parity") := -1,
        ("su2_turn") := [ 19, 14 ],
        ("symbol") := "bar S_7^13"
      )
    ],
    ("multiplication_table") := [
      [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
      [ 1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26 ],
      [ 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12, 13, 0, 1, 17, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 14, 15 ],
      [ 3, 2, 5, 4, 7, 6, 8, 9, 11, 10, 13, 12, 1, 0, 16, 17, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26, 15, 14 ],
      [ 4, 5, 6, 7, 9, 8, 11, 10, 12, 13, 0, 1, 2, 3, 19, 18, 20, 21, 22, 23, 24, 25, 26, 27, 14, 15, 17, 16 ],
      [ 5, 4, 7, 6, 8, 9, 10, 11, 13, 12, 1, 0, 3, 2, 18, 19, 21, 20, 23, 22, 25, 24, 27, 26, 15, 14, 16, 17 ],
      [ 6, 7, 9, 8, 11, 10, 13, 12, 0, 1, 2, 3, 4, 5, 21, 20, 22, 23, 24, 25, 26, 27, 14, 15, 17, 16, 19, 18 ],
      [ 7, 6, 8, 9, 10, 11, 12, 13, 1, 0, 3, 2, 5, 4, 20, 21, 23, 22, 25, 24, 27, 26, 15, 14, 16, 17, 18, 19 ],
      [ 8, 9, 10, 11, 12, 13, 0, 1, 3, 2, 5, 4, 7, 6, 22, 23, 25, 24, 27, 26, 15, 14, 16, 17, 18, 19, 20, 21 ],
      [ 9, 8, 11, 10, 13, 12, 1, 0, 2, 3, 4, 5, 6, 7, 23, 22, 24, 25, 26, 27, 14, 15, 17, 16, 19, 18, 21, 20 ],
      [ 10, 11, 12, 13, 0, 1, 2, 3, 5, 4, 7, 6, 8, 9, 24, 25, 27, 26, 15, 14, 16, 17, 18, 19, 20, 21, 22, 23 ],
      [ 11, 10, 13, 12, 1, 0, 3, 2, 4, 5, 6, 7, 9, 8, 25, 24, 26, 27, 14, 15, 17, 16, 19, 18, 21, 20, 23, 22 ],
      [ 12, 13, 0, 1, 2, 3, 4, 5, 7, 6, 8, 9, 10, 11, 26, 27, 15, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 ],
      [ 13, 12, 1, 0, 3, 2, 5, 4, 6, 7, 9, 8, 11, 10, 27, 26, 14, 15, 17, 16, 19, 18, 21, 20, 23, 22, 25, 24 ],
      [ 14, 15, 17, 16, 19, 18, 21, 20, 22, 23, 24, 25, 26, 27, 1, 0, 2, 3, 4, 5, 6, 7, 9, 8, 11, 10, 13, 12 ],
      [ 15, 14, 16, 17, 18, 19, 20, 21, 23, 22, 25, 24, 27, 26, 0, 1, 3, 2, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13 ],
      [ 16, 17, 18, 19, 20, 21, 22, 23, 25, 24, 27, 26, 15, 14, 2, 3, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 0, 1 ],
      [ 17, 16, 19, 18, 21, 20, 23, 22, 24, 25, 26, 27, 14, 15, 3, 2, 4, 5, 6, 7, 9, 8, 11, 10, 13, 12, 1, 0 ],
      [ 18, 19, 20, 21, 22, 23, 24, 25, 27, 26, 15, 14, 16, 17, 4, 5, 7, 6, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3 ],
      [ 19, 18, 21, 20, 23, 22, 25, 24, 26, 27, 14, 15, 17, 16, 5, 4, 6, 7, 9, 8, 11, 10, 13, 12, 1, 0, 3, 2 ],
      [ 20, 21, 22, 23, 24, 25, 26, 27, 15, 14, 16, 17, 18, 19, 6, 7, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5 ],
      [ 21, 20, 23, 22, 25, 24, 27, 26, 14, 15, 17, 16, 19, 18, 7, 6, 9, 8, 11, 10, 13, 12, 1, 0, 3, 2, 5, 4 ],
      [ 22, 23, 24, 25, 26, 27, 14, 15, 16, 17, 18, 19, 20, 21, 9, 8, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6, 7 ],
      [ 23, 22, 25, 24, 27, 26, 15, 14, 17, 16, 19, 18, 21, 20, 8, 9, 11, 10, 13, 12, 1, 0, 3, 2, 5, 4, 7, 6 ],
      [ 24, 25, 26, 27, 14, 15, 17, 16, 18, 19, 20, 21, 22, 23, 11, 10, 12, 13, 0, 1, 2, 3, 4, 5, 6, 7, 9, 8 ],
      [ 25, 24, 27, 26, 15, 14, 16, 17, 19, 18, 21, 20, 23, 22, 10, 11, 13, 12, 1, 0, 3, 2, 5, 4, 7, 6, 8, 9 ],
      [ 26, 27, 14, 15, 17, 16, 19, 18, 20, 21, 22, 23, 24, 25, 13, 12, 0, 1, 2, 3, 4, 5, 6, 7, 9, 8, 11, 10 ],
      [ 27, 26, 15, 14, 16, 17, 18, 19, 21, 20, 23, 22, 25, 24, 12, 13, 1, 0, 3, 2, 5, 4, 7, 6, 8, 9, 10, 11 ]
    ]
  ),
  ("fusion") := rec(
    ("identity") := "Ap",
    ("irreps") := [
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "1E3p",
      "2E3p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "1E3pp",
      "2E3pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E11hp",
      "E13hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp",
      "E11hpp",
      "E13hpp"
    ],
    ("kind") := "table",
    ("n_irreps") := 28,
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3p",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E3pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E1hp",
        ("diagonal") := false,
        ("display") := "E_5/2''",
        ("terms") := [ rec( ("irrep") := "E5hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "E_9/2''",
        ("terms") := [ rec( ("irrep") := "E9hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "E_1/2''",
        ("terms") := [ rec( ("irrep") := "E1hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "E_13/2''",
        ("terms") := [ rec( ("irrep") := "E13hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "E_3/2''",
        ("terms") := [ rec( ("irrep") := "E3hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "E_11/2''",
        ("terms") := [ rec( ("irrep") := "E11hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "E_7/2''",
        ("terms") := [ rec( ("irrep") := "E7hpp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "E_7/2'",
        ("terms") := [ rec( ("irrep") := "E7hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "E_3/2'",
        ("terms") := [ rec( ("irrep") := "E3hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "E_11/2'",
        ("terms") := [ rec( ("irrep") := "E11hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "E_1/2'",
        ("terms") := [ rec( ("irrep") := "E1hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "E_13/2'",
        ("terms") := [ rec( ("irrep") := "E13hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "E_5/2'",
        ("terms") := [ rec( ("irrep") := "E5hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E3pp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "E_9/2'",
        ("terms") := [ rec( ("irrep") := "E9hp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("antisymmetric") := [],
        ("b") := "E1hp",
        ("diagonal") := true,
        ("display") := "1E_1''",
        ("symmetric") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("antisymmetric") := [],
        ("b") := "E3hp",
        ("diagonal") := true,
        ("display") := "2E_3''",
        ("symmetric") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("antisymmetric") := [],
        ("b") := "E5hp",
        ("diagonal") := true,
        ("display") := "2E_2''",
        ("symmetric") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("antisymmetric") := [],
        ("b") := "E7hp",
        ("diagonal") := true,
        ("display") := "A''",
        ("symmetric") := [ rec( ("irrep") := "App", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("antisymmetric") := [],
        ("b") := "E9hp",
        ("diagonal") := true,
        ("display") := "1E_2''",
        ("symmetric") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E11hp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("antisymmetric") := [],
        ("b") := "E11hp",
        ("diagonal") := true,
        ("display") := "1E_3''",
        ("symmetric") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E13hp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("antisymmetric") := [],
        ("b") := "E13hp",
        ("diagonal") := true,
        ("display") := "2E_1''",
        ("symmetric") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E1hpp",
        ("diagonal") := false,
        ("display") := "2E_1'",
        ("terms") := [ rec( ("irrep") := "2E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "1E_1'",
        ("terms") := [ rec( ("irrep") := "1E1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "2E_3'",
        ("terms") := [ rec( ("irrep") := "2E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "1E_3'",
        ("terms") := [ rec( ("irrep") := "1E3p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "1E_2'",
        ("terms") := [ rec( ("irrep") := "1E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "2E_2'",
        ("terms") := [ rec( ("irrep") := "2E2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "A'",
        ("terms") := [ rec( ("irrep") := "Ap", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("antisymmetric") := [],
        ("b") := "E1hpp",
        ("diagonal") := true,
        ("display") := "2E_1''",
        ("symmetric") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E3hpp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("antisymmetric") := [],
        ("b") := "E3hpp",
        ("diagonal") := true,
        ("display") := "1E_3''",
        ("symmetric") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E5hpp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("antisymmetric") := [],
        ("b") := "E5hpp",
        ("diagonal") := true,
        ("display") := "1E_2''",
        ("symmetric") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E7hpp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "A''",
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_2''",
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("antisymmetric") := [],
        ("b") := "E7hpp",
        ("diagonal") := true,
        ("display") := "A''",
        ("symmetric") := [ rec( ("irrep") := "App", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "App", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E9hpp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_2''",
        ("terms") := [ rec( ("irrep") := "1E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_3''",
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hpp",
        ("antisymmetric") := [],
        ("b") := "E9hpp",
        ("diagonal") := true,
        ("display") := "2E_2''",
        ("symmetric") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E11hpp",
        ("diagonal") := false,
        ("display") := "1E_1''",
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "1E_3''",
        ("terms") := [ rec( ("irrep") := "1E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hpp",
        ("antisymmetric") := [],
        ("b") := "E11hpp",
        ("diagonal") := true,
        ("display") := "2E_3''",
        ("symmetric") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E3pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E11hpp",
        ("b") := "E13hpp",
        ("diagonal") := false,
        ("display") := "2E_1''",
        ("terms") := [ rec( ("irrep") := "2E1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "E13hpp",
        ("antisymmetric") := [],
        ("b") := "E13hpp",
        ("diagonal") := true,
        ("display") := "1E_1''",
        ("symmetric") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E1pp", ("mult") := 1 ) ]
      )
    ],
    ("vector_products") := "rotation/C7h#/fusion/products"
  ),
  ("group") := rec(
    ("abstract_type") := "Z_28",
    ("alternative_names") := [],
    ("altmann_T") := 65,
    ("automorphisms") := rec(
      ("class_orbits") := [
        [ "E" ],
        [ "bE" ],
        [ "C7", "bC72", "C73", "C74", "bC75", "C76" ],
        [ "bC7", "C72", "bC73", "bC74", "C75", "bC76" ],
        [ "sh", "bsh" ],
        [ "S7", "bS7", "S79", "bS79", "S73", "bS73", "S711", "bS711", "S75", "bS75", "S713", "bS713" ]
      ],
      ("induced_class_orbits") := [
        [ "E" ],
        [ "bE" ],
        [ "C7", "C76" ],
        [ "bC7", "bC76" ],
        [ "C72", "C75" ],
        [ "bC72", "bC75" ],
        [ "C73", "C74" ],
        [ "bC73", "bC74" ],
        [ "sh", "bsh" ],
        [ "S7", "S713" ],
        [ "bS7", "bS713" ],
        [ "S79", "S75" ],
        [ "bS79", "bS75" ],
        [ "S73", "S711" ],
        [ "bS73", "bS711" ]
      ],
      ("induced_irrep_orbits") := [
        [ "Ap" ],
        [ "1E1p", "2E1p" ],
        [ "1E2p", "2E2p" ],
        [ "1E3p", "2E3p" ],
        [ "App" ],
        [ "1E1pp", "2E1pp" ],
        [ "1E2pp", "2E2pp" ],
        [ "1E3pp", "2E3pp" ],
        [ "E1hp", "E1hpp" ],
        [ "E3hp", "E3hpp" ],
        [ "E5hp", "E5hpp" ],
        [ "E7hp", "E7hpp" ],
        [ "E9hp", "E9hpp" ],
        [ "E11hp", "E11hpp" ],
        [ "E13hp", "E13hpp" ]
      ],
      ("induced_order") := 2,
      ("inner_order") := 1,
      ("irrep_orbits") := [
        [ "Ap" ],
        [ "1E1p", "2E1p", "1E2p", "2E2p", "1E3p", "2E3p" ],
        [ "App" ],
        [ "1E1pp", "2E1pp", "1E2pp", "2E2pp", "1E3pp", "2E3pp" ],
        [
          "E1hp",
          "E3hp",
          "E5hp",
          "E9hp",
          "E11hp",
          "E13hp",
          "E1hpp",
          "E3hpp",
          "E5hpp",
          "E9hpp",
          "E11hpp",
          "E13hpp"
        ],
        [ "E7hp", "E7hpp" ]
      ],
      ("order") := 12,
      ("outer_order") := 12
    ),
    ("center") := rec(
      ("double_class") := "2C7h",
      ("index") := 1,
      ("node") := "n05",
      ("order") := 28,
      ("symbol") := "2C_7h"
    ),
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh" ),
    ("commutator_subgroup") := rec(
      ("double_class") := "C1",
      ("index") := 28,
      ("node") := "n00",
      ("order") := 1,
      ("symbol") := "C_1"
    ),
    ("conway_smith") := rec( ("reason") := "not-in-source", ("value") := fail ),
    ("cover_of") := "rotation/C7h#",
    ("gap_smallgroup_id") := [ 28, 2 ],
    ("hermann_mauguin") := "^d-14",
    ("hk") := rec( ("H") := "2C_14", ("K") := "2C_7" ),
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh"
    ),
    ("order") := 28,
    ("product_form") := rec(
      ("count") := rec( ("direct") := 1, ("semidirect") := 0 ),
      ("decomposable") := true,
      ("direct") := [
        rec(
          ("H") := rec(
            ("class_ids") := [ "C72", "C75", "E", "bC7", "bC73", "bC74", "bC76" ],
            ("class_size") := 1,
            ("double_class") := "C7",
            ("node") := "n03",
            ("order") := 7,
            ("symbol") := "C_7"
          ),
          ("K") := rec(
            ("class_ids") := [ "E", "bE", "bsh", "sh" ],
            ("class_size") := 1,
            ("double_class") := "2C1v",
            ("node") := "n02",
            ("order") := 4,
            ("symbol") := "2C_s"
          ),
          ("symbol") := "C_7 x 2C_s"
        )
      ],
      ("semidirect") := [],
      ("su2_subgroup") := rec(
        ("double_class") := "2C7",
        ("improper_complements") := [],
        ("index") := 2,
        ("node") := "n04",
        ("symbol") := "2C_7"
      )
    ),
    ("schur_multiplier") := rec( ("invariants") := [], ("order") := 1 ),
    ("su2_subgroup") := "2C_7",
    ("symbol") := "2C_7h",
    ("symmetry_number") := "rotation/C7h#/group/symmetry_number"
  ),
  ("harmonics") := "rotation/C7h#/fundamental_domain/harmonics",
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("degree") := 2, ("poly") := rec( ("1") := 1 ) ),
        rec( ("degree") := 28, ("poly") := rec( ("0") := 1 ) ),
        rec( ("degree") := 28, ("poly") := rec( ("28") := 1 ) )
      ],
      ("hilbert_series") := rec(
        ("denominator") := [ 2, 28 ],
        ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
      ),
      ("image_order") := 28,
      ("relation") := rec(
        ("degree") := 56,
        ("terms") := [
          rec( ("exponents") := [ 0, 1, 1 ], ("value") := -1 ),
          rec( ("exponents") := [ 28, 0, 0 ], ("value") := 1 )
        ]
      ),
      ("semi_invariants") := [
        rec(
          ("generators") := [
            rec( ("degree") := 12, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 16, ("poly") := rec( ("16") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_1'",
          ("irrep_id") := "1E1p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 12, ("poly") := rec( ("12") := 1 ) ),
            rec( ("degree") := 16, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_1'",
          ("irrep_id") := "2E1p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 4, ("poly") := rec( ("4") := 1 ) ),
            rec( ("degree") := 24, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_2'",
          ("irrep_id") := "1E2p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 4, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 24, ("poly") := rec( ("24") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_2'",
          ("irrep_id") := "2E2p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 8, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 20, ("poly") := rec( ("20") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_3'",
          ("irrep_id") := "1E3p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 8, ("poly") := rec( ("8") := 1 ) ),
            rec( ("degree") := 20, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_3'",
          ("irrep_id") := "2E3p"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 14, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 14, ("poly") := rec( ("14") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
          ),
          ("irrep") := "A''",
          ("irrep_id") := "App"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 2, ("poly") := rec( ("2") := 1 ) ),
            rec( ("degree") := 26, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_1''",
          ("irrep_id") := "1E1pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 2, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 26, ("poly") := rec( ("26") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_1''",
          ("irrep_id") := "2E1pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 10, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 18, ("poly") := rec( ("18") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_2''",
          ("irrep_id") := "1E2pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 10, ("poly") := rec( ("10") := 1 ) ),
            rec( ("degree") := 18, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_2''",
          ("irrep_id") := "2E2pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 6, ("poly") := rec( ("6") := 1 ) ),
            rec( ("degree") := 22, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "1E_3''",
          ("irrep_id") := "1E3pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 6, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 22, ("poly") := rec( ("22") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "2E_3''",
          ("irrep_id") := "2E3pp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 1, ("poly") := rec( ("1") := 1 ) ),
            rec( ("degree") := 27, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 3, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 25, ("poly") := rec( ("25") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 5, ("poly") := rec( ("5") := 1 ) ),
            rec( ("degree") := 23, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 7, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 21, ("poly") := rec( ("21") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 9, ("poly") := rec( ("9") := 1 ) ),
            rec( ("degree") := 19, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 11, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 17, ("poly") := rec( ("17") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 13, ("poly") := rec( ("13") := 1 ) ),
            rec( ("degree") := 15, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 1, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 27, ("poly") := rec( ("27") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 3, ("poly") := rec( ("3") := 1 ) ),
            rec( ("degree") := 25, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 5, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 23, ("poly") := rec( ("23") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 7, ("poly") := rec( ("7") := 1 ) ),
            rec( ("degree") := 21, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 9, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 19, ("poly") := rec( ("19") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 11, ("poly") := rec( ("11") := 1 ) ),
            rec( ("degree") := 17, ("poly") := rec( ("0") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp"
        ),
        rec(
          ("generators") := [
            rec( ("degree") := 13, ("poly") := rec( ("0") := 1 ) ),
            rec( ("degree") := 15, ("poly") := rec( ("15") := 1 ) )
          ],
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp"
        )
      ],
      ("type") := "A_27"
    ),
    ("molien") := rec(
      ("irreps") := [
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 4 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 4 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp"
        ),
        rec(
          ("dim") := 1,
          ("hilbert_series") := rec( ("denominator") := [ 28 ], ("numerator") := [ 1 ] ),
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp"
        )
      ],
      ("levels") := [
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E1hp", "E1hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E3hp", "E3hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E5hp", "E5hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("kind") := "complex pair",
          ("members") := [ "E7hp", "E7hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E9hp", "E9hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E11hp", "E11hpp" ]
        ),
        rec(
          ("dim") := 2,
          ("hilbert_series") := rec(
            ("denominator") := [ 2, 28 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("kind") := "complex pair",
          ("members") := [ "E13hp", "E13hpp" ]
        )
      ]
    ),
    ("vector_pairs") := "rotation/C7h#/invariants/vector_pairs"
  ),
  ("jj_configurations") := rec(
    ("levels") := [
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E1hp", "E1hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E1hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E1hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E3hp", "E3hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E3hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E3hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E5hp", "E5hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E5hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E5hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E7hp", "E7hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E7hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E7hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E9hp", "E9hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E9hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E9hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E11hp", "E11hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E11hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E11hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      ),
      rec(
        ("dim") := 2,
        ("kind") := "complex pair",
        ("members") := [ "E13hp", "E13hpp" ],
        ("powers") := [
          rec( ("n") := 0, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
          rec(
            ("n") := 1,
            ("terms") := [
              rec( ("irrep") := "E13hp", ("multiplicity") := 1 ),
              rec( ("irrep") := "E13hpp", ("multiplicity") := 1 )
            ]
          ),
          rec( ("n") := 2, ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] )
        ]
      )
    ],
    ("rule") := "Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C7h.json.gz",
    ("levels") := [
      rec(
        ("dimension") := 1,
        ("level") := "E1hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E3hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E5hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E7hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E9hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E11hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E13hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E1hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E3hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E5hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E7hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E9hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E11hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "E13hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("polar") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ap", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 4,
          ("splits_first_order") := rec( ("axial") := [ 1 ], ("polar") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 4, 0, 4, 0 ] ),
          ("polar") := rec( ("count") := [ 2, 0, 4, 0, 4 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 4, 0, 0, 0, 0, 2, 0, 2 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 4 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ap", ("multiplicity") := 4 ),
            rec( ("irrep") := "1E2p", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1pp", ("multiplicity") := 3 ),
            rec( ("irrep") := "1E3pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec( ("axial") := [ 1 ], ("polar") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 10, 0, 16, 2 ] ),
          ("polar") := rec( ("count") := [ 4, 0, 14, 0, 16 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 0, 10, 0, 6, 2, 0, 10, 0, 4 ] ),
          ("polar") := rec( ("denominator") := [ 2, 7 ], ("numerator") := [ 4, 0, 10, 0, 2, 6, 0, 10 ] )
        )
      )
    ]
  ),
  ("orbifold") := "rotation/C7h#/orbifold",
  ("schema") := "point-group-atlas/double/group/1",
  ("spin_orbit_levels") := rec(
    ("levels") := [
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "A'",
        ("orbital_id") := "Ap",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_1'",
        ("orbital_id") := "1E1p",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_1'",
        ("orbital_id") := "2E1p",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_2'",
        ("orbital_id") := "1E2p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_2'",
        ("orbital_id") := "2E2p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_3'",
        ("orbital_id") := "1E3p",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_3'",
        ("orbital_id") := "2E3p",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "A''",
        ("orbital_id") := "App",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_1''",
        ("orbital_id") := "1E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_1''",
        ("orbital_id") := "2E1pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_2''",
        ("orbital_id") := "1E2pp",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "A''", ("irrep_id") := "App", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_2''",
        ("orbital_id") := "2E2pp",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1'", ("irrep_id") := "2E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2'", ("irrep_id") := "1E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3'", ("irrep_id") := "2E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1''", ("irrep_id") := "1E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2''", ("irrep_id") := "2E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3''", ("irrep_id") := "1E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "1E_3''",
        ("orbital_id") := "1E3pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 1
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 2
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 3
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 4
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 5
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "A'", ("irrep_id") := "Ap", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_1'", ("irrep_id") := "1E1p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_2'", ("irrep_id") := "2E2p", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_3'", ("irrep_id") := "1E3p", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_1''", ("irrep_id") := "2E1pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "1E_2''", ("irrep_id") := "1E2pp", ("multiplicity") := 1 ),
          rec( ("irrep") := "2E_3''", ("irrep_id") := "2E3pp", ("multiplicity") := 1 )
        ],
        ("twoS") := 6
      ),
      rec(
        ("orbital") := "2E_3''",
        ("orbital_id") := "2E3pp",
        ("terms") := [
          rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("multiplicity") := 1 ),
          rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("multiplicity") := 1 )
        ],
        ("twoS") := 7
      )
    ],
    ("twoS_range") := [ 1, 7 ]
  ),
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2'",
                ("irrep_id") := "E1hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2''",
                ("irrep_id") := "E1hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "A'",
            ("orbital_id") := "Ap"
          )
        ],
        ("shell") := "s"
      ),
      rec(
        ("functions") := [ "p_x", "p_y", "p_z" ],
        ("l") := 1,
        ("levels") := [
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2'",
                ("irrep_id") := "E11hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2''",
                ("irrep_id") := "E13hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("c") := E(4), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_1'",
            ("orbital_id") := "1E1p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2'",
                ("irrep_id") := "E13hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2''",
                ("irrep_id") := "E11hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("c") := -1*E(4), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_1'",
            ("orbital_id") := "2E1p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2'",
                ("irrep_id") := "E13hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2''",
                ("irrep_id") := "E13hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := -1, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "A''",
            ("orbital_id") := "App"
          )
        ],
        ("shell") := "p"
      ),
      rec(
        ("functions") := [ "d_z2", "d_x2-y2", "d_xy", "d_yz", "d_zx" ],
        ("l") := 2,
        ("levels") := [
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2'",
                ("irrep_id") := "E1hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2''",
                ("irrep_id") := "E1hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "A'",
            ("orbital_id") := "Ap"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_5/2'",
                ("irrep_id") := "E5hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("c") := 2*E(4), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_3/2''",
                ("irrep_id") := "E3hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("c") := 2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_2'",
            ("orbital_id") := "1E2p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_3/2'",
                ("irrep_id") := "E3hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("c") := 2*E(4), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_5/2''",
                ("irrep_id") := "E5hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("c") := -2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_2'",
            ("orbital_id") := "2E2p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2'",
                ("irrep_id") := "E1hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("c") := -1*E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_3/2''",
                ("irrep_id") := "E3hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("c") := -1*E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_1''",
            ("orbital_id") := "1E1pp"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_3/2'",
                ("irrep_id") := "E3hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("c") := E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_1/2''",
                ("irrep_id") := "E1hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("c") := -1*E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_1''",
            ("orbital_id") := "2E1pp"
          )
        ],
        ("shell") := "d"
      ),
      rec(
        ("functions") := [ "f_z3", "f_xz2", "f_yz2", "f_z(x2-y2)", "f_xyz", "f_x(x2-3y2)", "f_y(3x2-y2)" ],
        ("l") := 3,
        ("levels") := [
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2'",
                ("irrep_id") := "E11hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2''",
                ("irrep_id") := "E13hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("c") := E(4), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_1'",
            ("orbital_id") := "1E1p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2'",
                ("irrep_id") := "E13hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2''",
                ("irrep_id") := "E11hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("c") := -1*E(4), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_1'",
            ("orbital_id") := "2E1p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_7/2'",
                ("irrep_id") := "E7hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_9/2''",
                ("irrep_id") := "E9hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("c") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_3'",
            ("orbital_id") := "1E3p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_9/2'",
                ("irrep_id") := "E9hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("c") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_7/2''",
                ("irrep_id") := "E7hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("c") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_3'",
            ("orbital_id") := "2E3p"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2'",
                ("irrep_id") := "E13hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := 1, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_13/2''",
                ("irrep_id") := "E13hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("c") := -1, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "A''",
            ("orbital_id") := "App"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2'",
                ("irrep_id") := "E11hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("c") := 2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_9/2''",
                ("irrep_id") := "E9hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("c") := 2*E(4), ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "1E_2''",
            ("orbital_id") := "1E2pp"
          ),
          rec(
            ("blocks") := [
              rec(
                ("dim") := 1,
                ("irrep") := "E_9/2'",
                ("irrep_id") := "E9hp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("c") := -2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("dim") := 1,
                ("irrep") := "E_11/2''",
                ("irrep_id") := "E11hpp",
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("c") := -1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("c") := 2*E(4), ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("multiplicity") := 1,
            ("orbital") := "2E_2''",
            ("orbital_id") := "2E2pp"
          )
        ],
        ("shell") := "f"
      )
    ]
  ),
  ("subduction_basis") := rec(
    ("allowed_m") := rec(
      ("modulus") := 27,
      ("residues") := [
        rec( ("irrep") := "E_1/2'", ("irrep_id") := "E1hp", ("residues") := [ 1 ] ),
        rec( ("irrep") := "E_3/2'", ("irrep_id") := "E3hp", ("residues") := [ 24, 25 ] ),
        rec( ("irrep") := "E_5/2'", ("irrep_id") := "E5hp", ("residues") := [ 4, 5 ] ),
        rec( ("irrep") := "E_7/2'", ("irrep_id") := "E7hp", ("residues") := [ 20, 21 ] ),
        rec( ("irrep") := "E_9/2'", ("irrep_id") := "E9hp", ("residues") := [ 8, 9 ] ),
        rec( ("irrep") := "E_11/2'", ("irrep_id") := "E11hp", ("residues") := [ 16, 17 ] ),
        rec( ("irrep") := "E_13/2'", ("irrep_id") := "E13hp", ("residues") := [ 12, 13 ] ),
        rec( ("irrep") := "E_1/2''", ("irrep_id") := "E1hpp", ("residues") := [ 26 ] ),
        rec( ("irrep") := "E_3/2''", ("irrep_id") := "E3hpp", ("residues") := [ 2, 3 ] ),
        rec( ("irrep") := "E_5/2''", ("irrep_id") := "E5hpp", ("residues") := [ 22, 23 ] ),
        rec( ("irrep") := "E_7/2''", ("irrep_id") := "E7hpp", ("residues") := [ 6, 7 ] ),
        rec( ("irrep") := "E_9/2''", ("irrep_id") := "E9hpp", ("residues") := [ 18, 19 ] ),
        rec( ("irrep") := "E_11/2''", ("irrep_id") := "E11hpp", ("residues") := [ 10, 11 ] ),
        rec( ("irrep") := "E_13/2''", ("irrep_id") := "E13hpp", ("residues") := [ 14, 15 ] )
      ]
    ),
    ("closed_form") := rec(
      ("abelian_index") := 1,
      ("abelian_part") := "2C_Nh",
      ("cases") := [
        rec(
          ("case") := "2G abelian (there is no flip)",
          ("dim") := 1,
          ("kind") := "single_ket",
          ("vectors") := "|j,m>; for the second irrep of a complex pair (-1)^(j+m) |j,m>, the image under time reversal of the first irrep's |j,-m>; for a real irrep the copies |j,m>, -(-1)^(j-m) |j,-m> (m > 0), a pair"
        ),
        rec(
          ("case") := "chi_m != chi_-m",
          ("dim") := 2,
          ("kind") := "partner_pair",
          ("vectors") := "mu = 1: |j,m_1>; mu = 2: c |j,-m_1>, c = +1 or -1 (the partner law), both times i when c = (-1)^(j-m_1)"
        ),
        rec(
          ("case") := "chi_m = chi_-m, m > 0",
          ("dim") := 1,
          ("kind") := "pm_pair",
          ("vectors") := "|j,m> + s |j,-m>: s = +1 and s = -1 for the flip (C_2x, 0), s = +i and s = -i for the flip (sigma_v(xz), 0); for the second irrep of a complex pair times conj(s) (-1)^(j-m)"
        )
      ],
      ("flip") := rec( ("reason") := "not-defined-for-family", ("value") := fail ),
      ("multiplicity") := [
        rec(
          ("formula") := "floor(2J/28) + floor((2J+1)/28) + 1",
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp"
        ),
        rec(
          ("formula") := "floor((2J+3)/28) + floor((2J+25)/28)",
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp"
        ),
        rec(
          ("formula") := "floor((2J+5)/28) + floor((2J+23)/28)",
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp"
        ),
        rec( ("formula") := "floor((2J+7)/14)", ("irrep") := "E_7/2'", ("irrep_id") := "E7hp" ),
        rec(
          ("formula") := "floor((2J+9)/28) + floor((2J+19)/28)",
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp"
        ),
        rec(
          ("formula") := "floor((2J+11)/28) + floor((2J+17)/28)",
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp"
        ),
        rec(
          ("formula") := "floor((2J+13)/28) + floor((2J+15)/28)",
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp"
        ),
        rec(
          ("formula") := "floor(2J/28) + floor((2J+1)/28) + 1",
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp"
        ),
        rec(
          ("formula") := "floor((2J+3)/28) + floor((2J+25)/28)",
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp"
        ),
        rec(
          ("formula") := "floor((2J+5)/28) + floor((2J+23)/28)",
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp"
        ),
        rec(
          ("formula") := "floor((2J+7)/14)",
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp"
        ),
        rec(
          ("formula") := "floor((2J+9)/28) + floor((2J+19)/28)",
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp"
        ),
        rec(
          ("formula") := "floor((2J+11)/28) + floor((2J+17)/28)",
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp"
        ),
        rec(
          ("formula") := "floor((2J+13)/28) + floor((2J+15)/28)",
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp"
        )
      ],
      ("parity_label_map") := rec(
        ("E_1/2'") := "E_13/2''",
        ("E_1/2''") := "E_13/2'",
        ("E_11/2'") := "E_3/2''",
        ("E_11/2''") := "E_3/2'",
        ("E_13/2'") := "E_1/2''",
        ("E_13/2''") := "E_1/2'",
        ("E_3/2'") := "E_11/2''",
        ("E_3/2''") := "E_11/2'",
        ("E_5/2'") := "E_9/2''",
        ("E_5/2''") := "E_9/2'",
        ("E_7/2'") := "E_7/2''",
        ("E_7/2''") := "E_7/2'",
        ("E_9/2'") := "E_5/2''",
        ("E_9/2''") := "E_5/2'"
      ),
      ("parity_rule") := "D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity",
      ("structure_theorem") := "A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>"
    ),
    ("enumerated") := rec(
      ("block_count") := 132,
      ("blocks") := [
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 13,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -13,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 13,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -15,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -13,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 15,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 17,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 13,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -15,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -17,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -13,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 15,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -19,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 17,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 13,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -15,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 19,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 19 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -17,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -13,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := -13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 15,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("twoM") := 15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -3,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 5,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -7,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 21,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 21 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 9,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -19,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -11,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 17,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 13,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -15,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 3,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -5,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 7,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -21,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -21 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -9,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 19,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 19 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := 11,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := -17,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_twoM") := -13,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("dim") := 1,
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_twoM") := 15,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ) ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("generating_function") := rec(
      ("denominator") := [ 2, 28 ],
      ("numerators") := [
        rec(
          ("coefficients") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_1/2'",
          ("irrep_id") := "E1hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_3/2'",
          ("irrep_id") := "E3hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_5/2'",
          ("irrep_id") := "E5hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_7/2'",
          ("irrep_id") := "E7hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_9/2'",
          ("irrep_id") := "E9hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_11/2'",
          ("irrep_id") := "E11hp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1 ],
          ("irrep") := "E_13/2'",
          ("irrep_id") := "E13hp"
        ),
        rec(
          ("coefficients") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_1/2''",
          ("irrep_id") := "E1hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_3/2''",
          ("irrep_id") := "E3hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_5/2''",
          ("irrep_id") := "E5hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_7/2''",
          ("irrep_id") := "E7hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_9/2''",
          ("irrep_id") := "E9hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "E_11/2''",
          ("irrep_id") := "E11hpp"
        ),
        rec(
          ("coefficients") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1 ],
          ("irrep") := "E_13/2''",
          ("irrep_id") := "E13hpp"
        )
      ]
    ),
    ("integer_J") := "rotation/C7h#/subduction_basis",
    ("status") := "closed-form"
  ),
  ("subduction_embeddings") := rec(
    ("alternative_table_count") := 4,
    ("count") := 6,
    ("embeddings") := [
      rec(
        ("class_size") := 1,
        ("elements") := [ 0 ],
        ("id") := "n00",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0 ],
          ("setting") := []
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("preimage_node") := "n01",
        ("subgroup") := rec( ("double_class") := "C1", ("index") := 28, ("order") := 1, ("symbol") := "C_1" ),
        ("transversal") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ]
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 1 ],
        ("id") := "n01",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0, 1 ],
          ("setting") := [
            rec(
              ("g_class") := "bE",
              ("g_index") := 1,
              ("g_symbol") := "bar E",
              ("h_index") := 1,
              ("h_symbol") := "bar E"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hpp",
            ("terms") := [ rec( ("irrep") := "A1h", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("double_class") := "2C1", ("index") := 14, ("order") := 2, ("symbol") := "2C_1" ),
        ("transversal") := [ 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26 ],
        ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/0/subduction"
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 1, 15, 14 ],
            ("setting") := [
              rec(
                ("g_class") := "bE",
                ("g_index") := 1,
                ("g_symbol") := "bar E",
                ("h_index") := 1,
                ("h_symbol") := "bar E"
              ),
              rec(
                ("g_class") := "bsh",
                ("g_index") := 15,
                ("g_symbol") := "bar sigma_h",
                ("h_index") := 2,
                ("h_symbol") := "sigma_v"
              )
            ],
            ("subduction") := [
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              )
            ],
            ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/1/subduction"
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 1, 14, 15 ],
        ("id") := "n02",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 1, 14, 15 ],
          ("setting") := [
            rec(
              ("g_class") := "bE",
              ("g_index") := 1,
              ("g_symbol") := "bar E",
              ("h_index") := 1,
              ("h_symbol") := "bar E"
            ),
            rec(
              ("g_class") := "sh",
              ("g_index") := 14,
              ("g_symbol") := "sigma_h",
              ("h_index") := 2,
              ("h_symbol") := "sigma_v"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("double_class") := "2C1v", ("index") := 7, ("order") := 4, ("symbol") := "2C_1v" ),
        ("transversal") := [ 0, 2, 4, 6, 8, 10, 12 ],
        ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/1/subduction"
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 3, 4, 7, 9, 10, 13 ],
        ("id") := "n03",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 3, 4, 7, 9, 10, 13 ],
          ("setting") := [
            rec(
              ("g_class") := "bC7",
              ("g_index") := 3,
              ("g_symbol") := "bar C_7",
              ("h_index") := 1,
              ("h_symbol") := "C_7"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("preimage_node") := "n04",
        ("subgroup") := rec( ("double_class") := "C7", ("index") := 4, ("order") := 7, ("symbol") := "C_7" ),
        ("transversal") := [ 0, 1, 14, 15 ]
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 1, 12, 13, 10, 11, 8, 9, 6, 7, 4, 5, 2, 3 ],
            ("setting") := [
              rec(
                ("g_class") := "bE",
                ("g_index") := 1,
                ("g_symbol") := "bar E",
                ("h_index") := 1,
                ("h_symbol") := "bar E"
              ),
              rec(
                ("g_class") := "C76",
                ("g_index") := 12,
                ("g_symbol") := "C_7^6",
                ("h_index") := 2,
                ("h_symbol") := "C_7"
              )
            ],
            ("subduction") := [
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E3h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hp",
                ("terms") := [ rec( ("irrep") := "1E3h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E5h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hp",
                ("terms") := [ rec( ("irrep") := "2E5h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "A7h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hp",
                ("terms") := [ rec( ("irrep") := "A7h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E5h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hp",
                ("terms") := [ rec( ("irrep") := "1E5h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E3h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hp",
                ("terms") := [ rec( ("irrep") := "2E3h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hpp",
                ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E3h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hpp",
                ("terms") := [ rec( ("irrep") := "2E3h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E5h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hpp",
                ("terms") := [ rec( ("irrep") := "1E5h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "A7h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hpp",
                ("terms") := [ rec( ("irrep") := "A7h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E5h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hpp",
                ("terms") := [ rec( ("irrep") := "2E5h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E3h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hpp",
                ("terms") := [ rec( ("irrep") := "1E3h", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1h",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hpp",
                ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
              )
            ],
            ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/2/alternative_settings/0/subduction"
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ],
        ("id") := "n04",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ],
          ("setting") := [
            rec(
              ("g_class") := "bE",
              ("g_index") := 1,
              ("g_symbol") := "bar E",
              ("h_index") := 1,
              ("h_symbol") := "bar E"
            ),
            rec(
              ("g_class") := "C7",
              ("g_index") := 2,
              ("g_symbol") := "C_7",
              ("h_index") := 2,
              ("h_symbol") := "C_7"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E3h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hp",
            ("terms") := [ rec( ("irrep") := "2E3h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E5h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hp",
            ("terms") := [ rec( ("irrep") := "1E5h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A7h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hp",
            ("terms") := [ rec( ("irrep") := "A7h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E5h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hp",
            ("terms") := [ rec( ("irrep") := "2E5h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E3h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hp",
            ("terms") := [ rec( ("irrep") := "1E3h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hpp",
            ("terms") := [ rec( ("irrep") := "2E1h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E3h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hpp",
            ("terms") := [ rec( ("irrep") := "1E3h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E5h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hpp",
            ("terms") := [ rec( ("irrep") := "2E5h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A7h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hpp",
            ("terms") := [ rec( ("irrep") := "A7h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E5h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hpp",
            ("terms") := [ rec( ("irrep") := "1E5h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E3h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hpp",
            ("terms") := [ rec( ("irrep") := "2E3h", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1h",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hpp",
            ("terms") := [ rec( ("irrep") := "1E1h", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("double_class") := "2C7", ("index") := 2, ("order") := 14, ("symbol") := "2C_7" ),
        ("transversal") := [ 0, 14 ],
        ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/2/subduction"
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 1, 12, 13, 10, 11, 8, 9, 6, 7, 4, 5, 2, 3, 15, 14, 26, 27, 24, 25, 22, 23, 20, 21, 18, 19, 16, 17 ],
            ("setting") := [
              rec(
                ("g_class") := "bE",
                ("g_index") := 1,
                ("g_symbol") := "bar E",
                ("h_index") := 1,
                ("h_symbol") := "bar E"
              ),
              rec(
                ("g_class") := "C76",
                ("g_index") := 12,
                ("g_symbol") := "C_7^6",
                ("h_index") := 2,
                ("h_symbol") := "C_7"
              ),
              rec(
                ("g_class") := "bsh",
                ("g_index") := 15,
                ("g_symbol") := "bar sigma_h",
                ("h_index") := 14,
                ("h_symbol") := "sigma_h"
              )
            ],
            ("subduction") := [
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E1hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hp",
                ("terms") := [ rec( ("irrep") := "E1hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E3hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hp",
                ("terms") := [ rec( ("irrep") := "E3hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E5hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hp",
                ("terms") := [ rec( ("irrep") := "E5hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E7hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hp",
                ("terms") := [ rec( ("irrep") := "E7hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E9hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hp",
                ("terms") := [ rec( ("irrep") := "E9hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E11hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hp",
                ("terms") := [ rec( ("irrep") := "E11hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E13hpp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hp",
                ("terms") := [ rec( ("irrep") := "E13hpp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E1hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E1hpp",
                ("terms") := [ rec( ("irrep") := "E1hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E3hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E3hpp",
                ("terms") := [ rec( ("irrep") := "E3hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E5hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E5hpp",
                ("terms") := [ rec( ("irrep") := "E5hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E7hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E7hpp",
                ("terms") := [ rec( ("irrep") := "E7hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E9hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E9hpp",
                ("terms") := [ rec( ("irrep") := "E9hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E11hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E11hpp",
                ("terms") := [ rec( ("irrep") := "E11hp", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "E13hp",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "E13hpp",
                ("terms") := [ rec( ("irrep") := "E13hp", ("multiplicity") := 1 ) ]
              )
            ],
            ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/3/alternative_settings/0/subduction"
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
        ("id") := "n05",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("setting") := [
            rec(
              ("g_class") := "bE",
              ("g_index") := 1,
              ("g_symbol") := "bar E",
              ("h_index") := 1,
              ("h_symbol") := "bar E"
            ),
            rec(
              ("g_class") := "C7",
              ("g_index") := 2,
              ("g_symbol") := "C_7",
              ("h_index") := 2,
              ("h_symbol") := "C_7"
            ),
            rec(
              ("g_class") := "sh",
              ("g_index") := 14,
              ("g_symbol") := "sigma_h",
              ("h_index") := 14,
              ("h_symbol") := "sigma_h"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 28,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E1hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hp",
            ("terms") := [ rec( ("irrep") := "E1hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E3hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hp",
            ("terms") := [ rec( ("irrep") := "E3hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E5hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hp",
            ("terms") := [ rec( ("irrep") := "E5hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E7hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hp",
            ("terms") := [ rec( ("irrep") := "E7hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E9hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hp",
            ("terms") := [ rec( ("irrep") := "E9hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E11hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hp",
            ("terms") := [ rec( ("irrep") := "E11hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E13hp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hp",
            ("terms") := [ rec( ("irrep") := "E13hp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E1hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E1hpp",
            ("terms") := [ rec( ("irrep") := "E1hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E3hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E3hpp",
            ("terms") := [ rec( ("irrep") := "E3hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E5hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E5hpp",
            ("terms") := [ rec( ("irrep") := "E5hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E7hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E7hpp",
            ("terms") := [ rec( ("irrep") := "E7hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E9hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E9hpp",
            ("terms") := [ rec( ("irrep") := "E9hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E11hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E11hpp",
            ("terms") := [ rec( ("irrep") := "E11hpp", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "E13hpp",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "E13hpp",
            ("terms") := [ rec( ("irrep") := "E13hpp", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("double_class") := "2C7h", ("index") := 1, ("order") := 28, ("symbol") := "2C_7h" ),
        ("transversal") := [ 0 ],
        ("vector_subduction") := "rotation/C7h#/subduction_embeddings/embeddings/3/subduction"
      )
    ],
    ("embeddings_with_alternative_settings") := 4
  ),
  ("subduction_parent") := rec(
    ("domain") := "half-integer J",
    ("embedding") := rec( ("id") := "2C_7h/standard" ),
    ("integer_J") := "rotation/C7h#/subduction_o3",
    ("parities") := rec(
      ("g") := rec(
        ("increment") := rec(
          ("E11hp") := 2,
          ("E11hpp") := 2,
          ("E13hp") := 2,
          ("E13hpp") := 2,
          ("E1hp") := 2,
          ("E1hpp") := 2,
          ("E3hp") := 2,
          ("E3hpp") := 2,
          ("E5hp") := 2,
          ("E5hpp") := 2,
          ("E7hp") := 2,
          ("E7hpp") := 2,
          ("E9hp") := 2,
          ("E9hpp") := 2
        ),
        ("residues") := [
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          )
        ],
        ("table") := [
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 0,
            ("E13hpp") := 0,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          )
        ]
      ),
      ("u") := rec(
        ("increment") := rec(
          ("E11hp") := 2,
          ("E11hpp") := 2,
          ("E13hp") := 2,
          ("E13hpp") := 2,
          ("E1hp") := 2,
          ("E1hpp") := 2,
          ("E3hp") := 2,
          ("E3hpp") := 2,
          ("E5hp") := 2,
          ("E5hpp") := 2,
          ("E7hp") := 2,
          ("E7hpp") := 2,
          ("E9hp") := 2,
          ("E9hpp") := 2
        ),
        ("residues") := [
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          )
        ],
        ("table") := [
          rec(
            ("E11hp") := 0,
            ("E11hpp") := 0,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 0,
            ("E9hpp") := 0
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 0,
            ("E7hpp") := 0,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 0,
            ("E5hpp") := 0,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 0,
            ("E3hpp") := 0,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 0,
            ("E1hpp") := 0,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 1,
            ("E1hpp") := 1,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 1,
            ("E3hpp") := 1,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 1,
            ("E5hpp") := 1,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 1,
            ("E7hpp") := 1,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 1,
            ("E9hpp") := 1
          ),
          rec(
            ("E11hp") := 1,
            ("E11hpp") := 1,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 1,
            ("E13hpp") := 1,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 2,
            ("E13hpp") := 2,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 2,
            ("E11hpp") := 2,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 2,
            ("E9hpp") := 2
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 2,
            ("E7hpp") := 2,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 2,
            ("E5hpp") := 2,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 2,
            ("E3hpp") := 2,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 2,
            ("E1hpp") := 2,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          ),
          rec(
            ("E11hp") := 3,
            ("E11hpp") := 3,
            ("E13hp") := 3,
            ("E13hpp") := 3,
            ("E1hp") := 3,
            ("E1hpp") := 3,
            ("E3hp") := 3,
            ("E3hpp") := 3,
            ("E5hp") := 3,
            ("E5hpp") := 3,
            ("E7hp") := 3,
            ("E7hpp") := 3,
            ("E9hp") := 3,
            ("E9hpp") := 3
          )
        ]
      )
    ),
    ("period") := 14,
    ("twoJ_max_tabulated") := 41
  ),
  ("subgroup_lattice") := rec(
    ("counts") := rec(
      ("double_classes") := 6,
      ("double_classes_by_order") := rec( ("1") := 1, ("14") := 1, ("2") := 1, ("28") := 1, ("4") := 1, ("7") := 1 ),
      ("g_classes") := 6,
      ("g_classes_by_order") := rec( ("1") := 1, ("14") := 1, ("2") := 1, ("28") := 1, ("4") := 1, ("7") := 1 ),
      ("subgroups") := 6
    ),
    ("edges") := [
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n00",
        ("upper") := "n01",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 1 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 7,
        ("lower") := "n00",
        ("upper") := "n03",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 3, 4, 7, 9, 10, 13 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n01",
        ("upper") := "n02",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 1 ],
          ("lower_poles") := [ rec( ("kind") := "none" ), rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E", "bar E" ],
          ("upper_elements") := [ 0, 1, 14, 15 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 7,
        ("lower") := "n01",
        ("upper") := "n04",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 1 ],
          ("lower_poles") := [ rec( ("kind") := "none" ), rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E", "bar E" ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 7,
        ("lower") := "n02",
        ("upper") := "n05",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 1, 14, 15 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" )
          ],
          ("lower_symbols") := [ "E", "bar E", "sigma_h", "bar sigma_h" ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n03",
        ("upper") := "n04",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 3, 4, 7, 9, 10, 13 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
          ],
          ("lower_symbols") := [ "E", "bar C_7", "C_7^2", "bar C_7^3", "bar C_7^4", "C_7^5", "bar C_7^6" ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n04",
        ("upper") := "n05",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
          ],
          ("lower_symbols") := [
            "E",
            "bar E",
            "C_7",
            "bar C_7",
            "C_7^2",
            "bar C_7^2",
            "C_7^3",
            "bar C_7^3",
            "C_7^4",
            "bar C_7^4",
            "C_7^5",
            "bar C_7^5",
            "C_7^6",
            "bar C_7^6"
          ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ]
        )
      )
    ],
    ("nodes") := [
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "C1",
        ("double_symbol") := "C_1",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E" ],
            ("elements") := [ 0 ],
            ("poles") := [ rec( ("kind") := "none" ) ],
            ("symbols") := [ "E" ]
          )
        ),
        ("id") := "n00",
        ("index") := 28,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 1
      ),
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "2C1",
        ("double_symbol") := "2C_1",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 1 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E", "bE" ],
            ("elements") := [ 0, 1 ],
            ("poles") := [ rec( ("kind") := "none" ), rec( ("kind") := "none" ) ],
            ("symbols") := [ "E", "bar E" ]
          )
        ),
        ("id") := "n01",
        ("index") := 14,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 2
      ),
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "2C1v",
        ("double_symbol") := "2C_s",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec(
              ("conjugator") := 0,
              ("conjugator_symbol") := "E",
              ("elements") := [ 0, 1, 14, 15 ]
            )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E", "bE", "bsh", "sh" ],
            ("elements") := [ 0, 1, 14, 15 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" )
            ],
            ("symbols") := [ "E", "bar E", "sigma_h", "bar sigma_h" ]
          )
        ),
        ("id") := "n02",
        ("index") := 7,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 4
      ),
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "C7",
        ("double_symbol") := "C_7",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec(
              ("conjugator") := 0,
              ("conjugator_symbol") := "E",
              ("elements") := [ 0, 3, 4, 7, 9, 10, 13 ]
            )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C72", "C75", "E", "bC7", "bC73", "bC74", "bC76" ],
            ("elements") := [ 0, 3, 4, 7, 9, 10, 13 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [ "E", "bar C_7", "C_7^2", "bar C_7^3", "bar C_7^4", "C_7^5", "bar C_7^6" ]
          )
        ),
        ("id") := "n03",
        ("index") := 4,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 7
      ),
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "2C7",
        ("double_symbol") := "2C_7",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec(
              ("conjugator") := 0,
              ("conjugator_symbol") := "E",
              ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ]
            )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C7", "C72", "C73", "C74", "C75", "C76", "E", "bC7", "bC72", "bC73", "bC74", "bC75", "bC76", "bE" ],
            ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [
              "E",
              "bar E",
              "C_7",
              "bar C_7",
              "C_7^2",
              "bar C_7^2",
              "C_7^3",
              "bar C_7^3",
              "C_7^4",
              "bar C_7^4",
              "C_7^5",
              "bar C_7^5",
              "C_7^6",
              "bar C_7^6"
            ]
          )
        ),
        ("id") := "n04",
        ("index") := 2,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 14
      ),
      rec(
        ("centralizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("class_size") := 1,
        ("double_class") := "2C7h",
        ("double_symbol") := "2C_7h",
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec(
              ("conjugator") := 0,
              ("conjugator_symbol") := "E",
              ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ]
            )
          ],
          ("representative") := rec(
            ("class_ids") := [
              "C7",
              "C72",
              "C73",
              "C74",
              "C75",
              "C76",
              "E",
              "S7",
              "S711",
              "S713",
              "S73",
              "S75",
              "S79",
              "bC7",
              "bC72",
              "bC73",
              "bC74",
              "bC75",
              "bC76",
              "bE",
              "bS7",
              "bS711",
              "bS713",
              "bS73",
              "bS75",
              "bS79",
              "bsh",
              "sh"
            ],
            ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [
              "E",
              "bar E",
              "C_7",
              "bar C_7",
              "C_7^2",
              "bar C_7^2",
              "C_7^3",
              "bar C_7^3",
              "C_7^4",
              "bar C_7^4",
              "C_7^5",
              "bar C_7^5",
              "C_7^6",
              "bar C_7^6",
              "sigma_h",
              "bar sigma_h",
              "S_7",
              "bar S_7",
              "S_7^9",
              "bar S_7^9",
              "S_7^3",
              "bar S_7^3",
              "S_7^11",
              "bar S_7^11",
              "S_7^5",
              "bar S_7^5",
              "S_7^13",
              "bar S_7^13"
            ]
          )
        ),
        ("id") := "n05",
        ("index") := 1,
        ("normal") := true,
        ("normalizer") := rec(
          ("elements") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ],
          ("node") := "n05"
        ),
        ("normalizer_order") := 28,
        ("order") := 28
      )
    ]
  ),
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E1hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E3hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E5hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E7hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E9hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E11hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E13hp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E1hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E3hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E5hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E7hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E9hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E11hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "E13hpp",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 2, 14 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 10, ("1,2") := 0, ("1,3") := 22, ("2,1") := 0, ("2,2") := 28, ("3,1") := 22 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 16, ("2,2") := 28, ("3,1") := 0 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 16,
            ("1,3") := 22,
            ("2,1") := 16,
            ("2,2") := 28,
            ("3,1") := 22
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 1, 14 ],
          ("numerator") := [ 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 4 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 28, ("1,2") := 0, ("1,3") := 74, ("2,1") := 0, ("2,2") := 92, ("3,1") := 74 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 50, ("2,2") := 92, ("3,1") := 2 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 28,
            ("1,2") := 50,
            ("1,3") := 74,
            ("2,1") := 50,
            ("2,2") := 92,
            ("3,1") := 74
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial") := rec(
          ("denominator") := [ 1, 1, 14 ],
          ("numerator") := [ 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4 ]
        ),
        ("polar") := rec( ("denominator") := [ 2, 2, 7 ], ("numerator") := [ 4, 0, 10, 0, 2, 6, 0, 10 ] )
      )
    )
  ]
);
